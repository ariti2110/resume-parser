import click
import json
from pathlib import Path
from extractor import ResumeExtractor


@click.group()
def cli():
    """Resume Parser CLI - Extract structured data from resumes."""
    pass


@cli.command()
@click.argument("file_path", type=click.Path(exists=True))
@click.option("--output", "-o", type=click.Path(), help="Output JSON file path (default: stdout)")
@click.option("--pretty", is_flag=True, help="Pretty print JSON output")
def parse(file_path, output, pretty):
    """Parse a resume and extract structured information.
    
    Example:
        python cli.py parse resume.pdf --pretty
        python cli.py parse resume.txt -o result.json
    """
    try:
        extractor = ResumeExtractor()
        result = extractor.parse(file_path)
        
        # Format output
        if pretty:
            json_output = json.dumps(result, indent=2)
        else:
            json_output = json.dumps(result)
        
        # Write to file or stdout
        if output:
            with open(output, "w") as f:
                f.write(json_output)
            click.echo(f"✓ Resume parsed successfully. Output: {output}")
        else:
            click.echo(json_output)
            
    except FileNotFoundError:
        click.echo(f"✗ File not found: {file_path}", err=True)
        raise click.Abort()
    except Exception as e:
        click.echo(f"✗ Error parsing resume: {str(e)}", err=True)
        raise click.Abort()


@cli.command()
@click.argument("file_path", type=click.Path(exists=True))
def preview(file_path):
    """Preview extracted information from a resume (human-readable format).
    
    Example:
        python cli.py preview resume.pdf
    """
    try:
        extractor = ResumeExtractor()
        result = extractor.parse(file_path)
        
        click.echo("\n" + "="*50)
        click.echo("RESUME PARSER - PREVIEW")
        click.echo("="*50)
        
        click.echo(f"\n📄 Name: {result['name'] or 'N/A'}")
        click.echo(f"📧 Email: {result['email'] or 'N/A'}")
        click.echo(f"📱 Phone: {result['phone'] or 'N/A'}")
        
        if result['skills']:
            click.echo(f"\n🔧 Skills ({len(result['skills'])})")
            for skill in result['skills'][:20]:
                click.echo(f"   • {skill}")
            if len(result['skills']) > 20:
                click.echo(f"   ... and {len(result['skills']) - 20} more")
        
        if result['experience']:
            click.echo(f"\n💼 Experience ({len(result['experience'])})")
            for i, exp in enumerate(result['experience'], 1):
                click.echo(f"   {i}. {exp.get('role', 'N/A')}")
                if exp.get('company'):
                    click.echo(f"      @ {exp['company']}")
                if exp.get('duration'):
                    click.echo(f"      {exp['duration']}")
        
        if result['education']:
            click.echo(f"\n🎓 Education ({len(result['education'])})")
            for edu in result['education']:
                click.echo(f"   • {edu.get('degree', 'N/A')}")
                if edu.get('institution'):
                    click.echo(f"     {edu['institution']}")
                if edu.get('year'):
                    click.echo(f"     ({edu['year']})")
        
        click.echo("\n" + "="*50 + "\n")
        
    except FileNotFoundError:
        click.echo(f"✗ File not found: {file_path}", err=True)
        raise click.Abort()
    except Exception as e:
        click.echo(f"✗ Error parsing resume: {str(e)}", err=True)
        raise click.Abort()


@cli.command()
@click.argument("file_path", type=click.Path(exists=True))
@click.argument("job_description", type=click.File("r"))
@click.option("--threshold", type=float, default=0.6, help="Match threshold (0-1)")
def match(file_path, job_description, threshold):
    """Match resume skills against a job description.
    
    Example:
        python cli.py match resume.pdf job_description.txt --threshold 0.7
    """
    try:
        extractor = ResumeExtractor()
        resume_data = extractor.parse(file_path)
        
        job_text = job_description.read()
        job_skills = extractor.extract_skills(job_text)
        resume_skills = set(resume_data['skills'])
        
        matched = resume_skills.intersection(set(job_skills))
        missing = set(job_skills) - resume_skills
        
        match_score = len(matched) / len(job_skills) if job_skills else 0
        
        click.echo("\n" + "="*50)
        click.echo("SKILL MATCH ANALYSIS")
        click.echo("="*50)
        click.echo(f"\nMatch Score: {match_score:.1%}")
        
        click.echo(f"\n✓ Matched Skills ({len(matched)})")
        for skill in sorted(matched):
            click.echo(f"   • {skill}")
        
        click.echo(f"\n✗ Missing Skills ({len(missing)})")
        for skill in sorted(missing):
            click.echo(f"   • {skill}")
        
        if match_score >= threshold:
            click.echo(f"\n✓ Match meets threshold ({threshold:.0%})")
        else:
            click.echo(f"\n⚠ Match below threshold ({threshold:.0%})")
        
        click.echo("\n" + "="*50 + "\n")
        
    except FileNotFoundError:
        click.echo(f"✗ File not found: {file_path}", err=True)
        raise click.Abort()
    except Exception as e:
        click.echo(f"✗ Error: {str(e)}", err=True)
        raise click.Abort()


if __name__ == "__main__":
    cli()

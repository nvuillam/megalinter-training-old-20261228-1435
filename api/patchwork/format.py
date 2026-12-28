"""Text helpers to display pull requests."""

import re
import os


def slugify( title ,max_length = 40 ):
    """Turn a pull request title into a short slug for a URL."""
    slug=re.sub( r'[^a-z0-9]+' , '-' , title.lower() ).strip( '-' )
    return slug[:max_length].rstrip( '-' )


def format_reviewers( reviewers ):
    """Join reviewer names as 'maya, leo and sam'."""
    names=[ r for r in reviewers if r ]
    if len( names )<2 :
        return ''.join( names )
    return ', '.join( names[:-1] )+' and '+names[-1]


def short_path( path ):
    """Return the last two parts of a path."""
    return os.sep.join( path.replace( '\\' , '/' ).split( '/' )[-2:] )

from django import template

register = template.Library()

@register.filter
def add_class(field, css_class):
    """
    Adds CSS class to Django form field widget.
    """
    attrs = field.field.widget.attrs or {}
    attrs['class'] = css_class
    return field.as_widget(attrs=attrs)

"""A pagination controller for HTMX pages"""

from django import template

register = template.Library()


@register.inclusion_tag("restaurants/includes/paginator.html", takes_context=True)
def htmx_paginator(context, target, url=None):
    request = context["request"]
    params = request.GET.copy()
    params.pop("page", None)
    extra = params.urlencode()

    return {
        "page_obj": context.get("page_obj"),
        "paginator": context.get("paginator"),
        "is_paginated": context.get("is_paginated"),
        "target": target,
        "listing_url": url or request.path,
        "query_prefix": f"{extra}&" if extra else "",
        "extra_params": list(params.items()),
    }

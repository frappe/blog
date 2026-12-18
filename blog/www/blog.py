import frappe

from blog.blog.doctype.blog_post.blog_post import get_list_context, get_more_posts

no_cache = 1


def get_context(context):
	form = frappe.form_dict
	context.update(get_list_context())
	context.update(
		get_more_posts(
			category=form.blog_category or form.category,
			blogger=form.blogger,
			txt=form.txt,
		)
	)

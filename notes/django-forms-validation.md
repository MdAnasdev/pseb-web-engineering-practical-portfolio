# Django Forms Validation Notes

## Core flow
- A bound form is created with submitted data, for example `form = ContactForm(request.POST)`.
- `form.is_valid()` runs validation and returns True or False.
- Only after `is_valid()` returns True should the view read `form.cleaned_data`.
- `cleaned_data` holds converted Python values, for example an IntegerField becomes an int, not a string.

## Field-level validation
- Define `clean_<fieldname>()` on the form to validate one field.
- Return the cleaned value from the method.
- Raise `forms.ValidationError("message")` to reject the value; the error is attached to that field.

## Form-level validation
- Override `clean()` when a rule depends on more than one field, such as start date before end date.
- Call `super().clean()` first and work with the returned dictionary.
- Use `self.add_error("field_name", "message")` to attach a cross-field error to a specific field.

## In the view and template
- On POST with a valid form: save or process, then redirect (Post/Redirect/Get) so a browser refresh does not resubmit.
- On POST with an invalid form: re-render the same template with the bound form so errors and entered values are preserved.
- In the template, `{{ form.as_p }}` renders fields with errors; `{% csrf_token %}` must be inside every POST form.

## Common mistakes
- Reading `request.POST` directly instead of `cleaned_data`, skipping type conversion and validation.
- Forgetting to return the value from a `clean_<fieldname>()` method, which sets the field to None.
- Redirecting after an invalid POST, which loses the error messages.

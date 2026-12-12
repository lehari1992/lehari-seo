# Capture and compare SEO signals

Run from the LeHari SEO repository. In a different workspace, use the absolute path to the installed or checked-out helper. Obtain rendered page captures using an authorized browser or the site's normal preview tools. Record the response status and header values when observed.

~~~bash
checker=plugins/lehari-seo/skills/seo-site-audit/scripts/page-signals.py
python3 "$checker" inspect /path/to/before.html --url https://example.com/service \
  --status 200 --no-x-robots-tag > /path/to/before.json
python3 "$checker" inspect /path/to/after.html --url https://example.com/service \
  --status 200 --x-robots-tag 'noindex' > /path/to/after.json
python3 "$checker" compare /path/to/before.json /path/to/after.json
~~~

Use the real header values. The command shows a hypothetical accidental noindex change. Repeat the flag if more than one X-Robots-Tag header was returned.

Keep labels, dates, locale, capture mode and build details alongside your reports. The parser works offline and reports literal document signals. It strips ordinary heading whitespace, sorts unordered metadata, and leaves failed or unsupplied observations explicit. It cannot perform URL Inspection, determine Google-selected canonical, measure field performance, or establish rich-result eligibility. Compare same-URL captures only and assess cross-URL moves with the migration map.

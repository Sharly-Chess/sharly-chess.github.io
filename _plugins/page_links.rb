# _plugins/page_links.rb
#
# Gives every documentation page an address that does not change when it moves:
# /p/<page_id>/ (and /fr/p/<page_id>/), which redirects to the page, keeping
# the section of the link (#...). The link icon of the headings copies these
# addresses (see _includes/stable_links.html), so that the links shared stay
# valid when the documentation is reorganised: keep the page_id of a page,
# and the {#id} of its headings, when moving or renaming them.

module SharlyChess
  class PageLinks < Jekyll::Generator
    safe true
    priority :lowest

    def generate(site)
      lang = site.respond_to?(:active_lang) ? site.active_lang : site.config['default_lang']
      seen = {}
      site.pages.each do |page|
        id = page.data['page_id']
        next unless id
        next if page.data['layout'] == 'help-redirect' || page.data['redirect_to']
        # Only the documentation pages (stable_link in _config.yml): the others,
        # such as the posts or the About page, do not move.
        next unless page.data['stable_link']
        page_lang = page.data['lang'] || page.name[/\.([a-z]{2})\.md\z/, 1]
        next if page_lang && page_lang != lang
        next if seen[id]
        seen[id] = page
      end
      seen.each do |id, page|
        link = Jekyll::PageWithoutAFile.new(site, site.source, "p/#{id}", 'index.html')
        link.content = ''
        link.data['layout'] = 'help-redirect'
        link.data['help_url'] = page.url
        link.data['sitemap'] = false
        link.data['search_exclude'] = true
        link.data['nav_exclude'] = true
        site.pages << link
      end
    end
  end
end

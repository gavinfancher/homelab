// @ts-check
import { defineConfig } from 'astro/config';

// One static page, no JavaScript shipped: the dashboard at dash.ui.gavinf.com (/).
// CSS is inlined, so the build is just index.html and favicon.svg: both fit in a ConfigMap
// (whose keys can't hold the slash in /_astro/...). See kustomization.yaml.
export default defineConfig({
  site: 'https://dash.ui.gavinf.com',
  build: { inlineStylesheets: 'always' },
});

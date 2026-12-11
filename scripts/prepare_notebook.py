"""Prepare a portable copy of the lecture for the local preview."""

import base64
from copy import deepcopy
import json
import os
from pathlib import Path
import re
import shutil


def extract_images(notebook, assets):
    names = {
        '4e363585-1e0a-4964-a443-fdf49c7b24e1.png': 'scikit-learn-api-workflow.png',
        'k-fold%20Cross%20Validation.png': 'k-fold-cross-validation.png',
    }
    assets.mkdir(parents=True, exist_ok=True)
    for cell in notebook['cells']:
        attachments = cell.get('attachments', {})
        if not attachments:
            continue
        source = ''.join(cell['source'])
        for key, name in names.items():
            if key not in attachments:
                continue
            (assets / name).write_bytes(base64.b64decode(attachments[key]['image/png']))
            source = source.replace(f'attachment:{key}', f'assets/{name}')
            del attachments[key]
        cell['source'] = source
        if not attachments:
            cell.pop('attachments')


def write_notebook(notebook, path):
    path.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


def replace_anchors(notebook):
    anchors = re.compile(r'''^(?P<heading>#{1,6} [^\n]+?)?[ \t]*<a id=(['"])(?P<label>[^'"]+)\2></a>[ \t]*$''', re.M)

    def label(match):
        anchor = f'({match["label"]})='
        heading = match['heading']
        return f'{anchor}\n{heading}' if heading else anchor

    for cell in notebook['cells']:
        if cell['cell_type'] == 'markdown':
            cell['source'] = anchors.sub(label, ''.join(cell['source']))


def main():
    demo = Path(__file__).resolve().parents[1]
    base_path = os.environ.get('BASE_URL', '').rstrip('/')
    web_root = os.environ.get('PUBLIC_SITE_URL', '').rstrip('/') or base_path
    filename = 'lecture-24-part-1.ipynb'
    run_url = f'{web_root}/lite/lab/index.html?path={filename}'
    presentation_url = f'{run_url}&presentation=1'
    homepage = (demo / 'index.md.in').read_text(encoding='utf-8')
    homepage = homepage.replace('{{run_notebook_url}}', run_url)
    homepage = homepage.replace('{{presentation_url}}', presentation_url)
    (demo / 'index.md').write_text(homepage, encoding='utf-8')

    original = demo.parent / 'JupyterNoteBooks' / (
        'Lecture 24-Key Functions and Algorithms in Scikit-Learn (sklearn)-Part 1.ipynb'
    )
    if not original.is_file():
        original = demo / 'source' / filename
    notebook = json.loads(original.read_text(encoding='utf-8'))
    notebook['metadata']['kernelspec'] = {
        'display_name': 'Python (Pyodide)',
        'language': 'python',
        'name': 'python',
    }
    archive = demo / 'lectures'
    interactive = demo / '_build' / 'lite-content'
    extract_images(notebook, archive / 'assets')
    shutil.copytree(archive / 'assets', interactive / 'assets', dirs_exist_ok=True)
    slide_style = Path(filename).with_suffix('.css')
    shutil.copyfile(demo / 'assets' / slide_style, interactive / slide_style)
    browser_notebook = deepcopy(notebook)
    for cell in browser_notebook['cells']:
        if cell['cell_type'] == 'markdown':
            cell['source'] = ''.join(cell['source']).replace('](assets/', f']({base_path}/lite/files/assets/')
    write_notebook(browser_notebook, interactive / filename)

    # The reading page has its own title. Start its notebook content at Contents.
    first_cell = notebook['cells'][0]
    if first_cell['cell_type'] == 'markdown':
        marker = '\n---\n\n## Contents\n'
        cover, separator, contents = ''.join(first_cell['source']).partition(marker)
        if separator and cover.startswith('# *面向数据与计算的 Python 编程*'):
            first_cell['source'] = '## Contents\n' + contents

    replace_anchors(notebook)
    notebook['cells'].insert(0, {
        'cell_type': 'markdown',
        'id': 'course-preview-title',
        'metadata': {},
        'source': (
            '---\n'
            'title: "Lecture 24 · Key Functions and Algorithms in Scikit-learn (Part 1)"\n'
            '---\n'
        ),
    })
    notebook['cells'].insert(1, {
        'cell_type': 'markdown',
        'id': 'course-preview-run-link',
        'metadata': {},
        'source': f'[在线运行 Lecture 24]({run_url}) · [幻灯片放映]({presentation_url})\n',
    })
    write_notebook(notebook, archive / filename)


if __name__ == '__main__':
    main()

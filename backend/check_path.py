import os
print('Current working directory:', os.getcwd())
print('Looking for docs in:', os.path.join(os.pardir, 'docs'))
print('Docs exists:', os.path.exists(os.path.join(os.pardir, 'docs')))
import glob
files = glob.glob('../docs/*.md')
print('Files in docs from relative path:', files)
print('Number of files:', len(files))
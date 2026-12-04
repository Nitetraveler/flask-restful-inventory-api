#!/bin/sh
set -e

flask --app wsgi init-db

exec "$@"

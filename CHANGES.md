# Release notes

This file contains releases history along with the most important changes.

## 1.0.11

Release: 2026-xx-xx

AI-assisted release.

* fixed issue with timezone config
* dependencies updated

## 1.0.10

Release: 2026-08-12

* fixed default uwsgi config and increased headers buffer size
* removed website comment field
* updated dependencies

## 1.0.9

Release: 2026-02-21

* fixed issued with displaying search widget HTML code on settings page (closes issue 1)
* added more instructions into `pyrengine-nginx-uwsgi.conf` (closes issue 2)
* updated documentation

## 1.0.8

Release: 2025-10-10

* updated target python version
* updated target postgres version
* updated dependencies
* fixed broken style for different resolutions
* added change administrator password page
* added missing translation strings

## 1.0.7

Release: 2024-11-20

* updated dependencies
* default blog style improvements
* files list is sorted now
* fixed notifications
* added missing email confirmation code
* confirmation element improvements

## 1.0.6

Released: 2024-06-01

* default blog style improvements

## 1.0.5

Released: 2024-03-31

* added images preview support

## 1.0.4

Released: 2024-03-29

* new blog style
* updated dependencies and libraries
* fixed warnings

## 1.0.3

Released: 2023-09-10

* added new embedded monospace font: Liberation mono
* added some custom styles for tables in articles

## 1.0.2

Released: 2023-09-04

* fixed errors in email templates
* fixed tags view
* fixed crash on backup file download

## 1.0.1

Released: 2023-09-04

* backups features added: create backup, delete backup
* fixed SELECT html element render, added missing "selected" attribute
* fixed broken translations
* added site search widget
* added favicon instructions
* fixed navigation link crash

## 1.0.0

Released 2023-09-03

Pyrengine is a new site engine for my personal blog. It's very simple but satisfies all my 
requirements.

Pyrengine is based on my previous project Pyrone rewritten in modern flask from ancient pyramid.

Key differences: no more users support except site admin, at least for now. So no registration,
no external logins via external services.

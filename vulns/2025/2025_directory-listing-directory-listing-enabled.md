---
title: 'directory-listing: Directory Listing Enabled'
cve: ''
severity: 低危
type: ''
vendor: ''
product: directory-listing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/miscellaneous/directory-listing.yaml
biupoc_url: https://poc.biu.life/ti/pKMwhjNREiAdX6mE_vocg-hMpFRnxbCNbuyxMN3v_Rm3sbobNajJolsH6C_lelQAc13rJjuCdHuH
references:
- https://portswigger.net/kb/issues/00600100_directory-listing
- https://www.cobalt.io/vulnerability-wiki/v4-access-control/directory-listing-enabled
- https://codesignal.com/learn/courses/a05-security-misconfiguration/lessons/directory-listing-enabled-understanding-and-mitigating-vulnerabilities
- https://www.invicti.com/learn/directory-listing
- https://cwiki.apache.org/confluence/display/httpd/DirectoryListings
- https://www.pentestpad.com/vulnerability-templates/directory-listing-enabled
- https://valencynetworks.com/kb/directory-listing-enabled-on-mentioned-path.html
- https://www.aptive.co.uk/blog/what-is-directory-listing/
- https://cwe.mitre.org/data/definitions/548.html
- https://security.stackexchange.com/questions/95262/what-security-problems-are-there-with-enabling-directory-listing-on-my-webserver
- https://www.acunetix.com/blog/articles/directory-listing-information-disclosure/
- https://www.zaproxy.org/docs/alerts/10033/
- https://www.tenable.com/plugins/was/98084
- https://www.invicti.com/blog/web-security/disable-directory-listing-web-servers
---

# directory-listing: Directory Listing Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pKMwhjNREiAdX6mE_vocg-hMpFRnxbCNbuyxMN3v_Rm3sbobNajJolsH6C_lelQAc13rJjuCdHuH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：directory-listing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Directory Indexing is a web server feature that allows the contents of a directory to be displayed when no index file is present. This can be a security risk as it can expose sensitive files, old backup or unreferenced files.

## PoC

```yaml
id: directory-listing

info:
  name: Directory Listing Enabled
  author: theMiddle
  severity: low
  description: Directory Indexing is a web server feature that allows the contents of a directory to be displayed when no index file is present. This can be a security risk as it can expose sensitive files, old backup or unreferenced files.
  impact: |
    Sensitive files and directories may be exposed to unauthorized users.
  remediation: |
    Disable directory listing in the web server configuration.
  reference:
    - https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/04-Review_Old_Backup_and_Unreferenced_Files_for_Sensitive_Information
    - https://portswigger.net/kb/issues/00600100_directory-listing
  metadata:
    max-request: 2
  tags: misc,generic,misconfig,fuzz,miscellaneous,vuln
flow: |
  function target_is_in_scope(url) {
    if (url.startsWith(template.http_1_host) || url.startsWith("/")) {
      return true;
    }
    return false;
  }

  http(1);

  if(template.links) {
    var path_checked = [];
    var paths = [];

    for(i=0; i<template.links.length; i++) {
      if (target_is_in_scope(template.links[i])) {

        var path = template.links[i].replace(template.http_1_host, "");
        var path_split = path.split("/");
        var path_to_check = "";

        for(p in path_split) {
          if (path_split[p] != "") {
            path_to_check += "/"+path_split[p];

            if (!path_checked.includes(path_to_check)) {
              path_checked.push(path_to_check);

              set("path_to_check", path_to_check);
              http(2);
            }
          }
        }

      }
    }
  }

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2
    matchers:
      - type: dsl
        internal: true
        dsl:
          - contains(header, "text/html")
          - status_code_1 == 200
        condition: and

    extractors:
      - type: xpath
        name: links
        part: body
        internal: true
        xpath:
          - "//*/@href|//*/@src"

  - method: GET
    path:
      - "{{BaseURL}}{{path_to_check}}"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Index of"
        case-insensitive: true

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100b9f50bf2eb904baae6f19772f5096d144e2ff1326ef569ca3057018afd81c940022100b09f4a5d4bd78a18a74696530a1ee2666e379fb3d587ea6056186fb9b1997f4f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_directory-listing-directory-listing-enabled.yaml`](../../pocs/2025/2025_directory-listing-directory-listing-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/miscellaneous/directory-listing.yaml
- https://portswigger.net/kb/issues/00600100_directory-listing
- https://www.cobalt.io/vulnerability-wiki/v4-access-control/directory-listing-enabled
- https://codesignal.com/learn/courses/a05-security-misconfiguration/lessons/directory-listing-enabled-understanding-and-mitigating-vulnerabilities
- https://www.invicti.com/learn/directory-listing
- https://cwiki.apache.org/confluence/display/httpd/DirectoryListings
- https://www.pentestpad.com/vulnerability-templates/directory-listing-enabled
- https://valencynetworks.com/kb/directory-listing-enabled-on-mentioned-path.html
- https://www.aptive.co.uk/blog/what-is-directory-listing/
- https://cwe.mitre.org/data/definitions/548.html
- https://security.stackexchange.com/questions/95262/what-security-problems-are-there-with-enabling-directory-listing-on-my-webserver
- https://www.acunetix.com/blog/articles/directory-listing-information-disclosure/
- https://www.zaproxy.org/docs/alerts/10033/
- https://www.tenable.com/plugins/was/98084
- https://www.invicti.com/blog/web-security/disable-directory-listing-web-servers

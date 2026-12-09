---
title: 'jetty-directory-listing: Eclipse Jetty - Directory Listing Enabled'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Eclipse Jetty
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jetty-directory-listing.yaml
biupoc_url: https://poc.biu.life/ti/oOEa_WWbiBCddpeFsyFVrk4F3RZndz5nx2EDwM3YOUv37dbN3xCj30Jp0OeHtJEbqbN2F-zi6n7zG784ibSl5s19wHHqpq9xvXIKAepb
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/jetty-directory-listing.yaml
- https://pentest-tools.com/vulnerabilities-exploits/eclipse-jetty-directory-listing-enabled_28385
- https://s4e.io/tools/eclipse-jetty-directory-listing-enabled-detection-scanner
- https://stackoverflow.com/questions/7217969/how-to-disable-directory-listing-for-jettys-webappcontext
- https://webtide.com/indexing-listing-vulnerability-in-jetty/
- https://www.eclipse.org/lists/jetty-announce/msg00130.html
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2019-10246
- https://www.cvedetails.com/cve/CVE-2019-10246/
- https://javadoc.jetty.org/jetty-9/org/eclipse/jetty/servlet/DefaultServlet.html
---

# jetty-directory-listing: Eclipse Jetty - Directory Listing Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oOEa_WWbiBCddpeFsyFVrk4F3RZndz5nx2EDwM3YOUv37dbN3xCj30Jp0OeHtJEbqbN2F-zi6n7zG784ibSl5s19wHHqpq9xvXIKAepb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Eclipse Jetty
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Eclipse Jetty server has directory listing enabled, which exposes the directory structure and file names to unauthenticated users. This can reveal sensitive files, backup files, configuration files, and aid attackers in reconnaissance.

## PoC

```yaml
id: jetty-directory-listing

info:
  name: Eclipse Jetty - Directory Listing Enabled
  author: ritikchaddha
  severity: low
  description: |
    Eclipse Jetty server has directory listing enabled, which exposes the directory structure and file names to unauthenticated users. This can reveal sensitive files, backup files, configuration files, and aid attackers in reconnaissance.
  impact: |
    Attackers can enumerate files and directories, discover hidden resources, backup files, configuration files, and potentially sensitive data that should not be publicly accessible.
  remediation: |
    Disable directory listing by setting dirAllowed to false in the DefaultServlet configuration or by setting allowDirectoryListing to false in WebAppContext. Add index files (index.html) to directories that should not list contents.
  reference:
    - https://www.eclipse.org/jetty/documentation/jetty-11/operations-guide/index.html
    - https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/04-Review_Old_Backup_and_Unreferenced_Files_for_Sensitive_Information
    - https://cwe.mitre.org/data/definitions/548.html
  metadata:
    verified: true
    max-request: 5
    shodan-query: "Server: Jetty"
    fofa-query: server="Jetty"
  tags: jetty,misconfig,exposure,listing,eclipse,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/"
      - "{{BaseURL}}/static/"
      - "{{BaseURL}}/resources/"
      - "{{BaseURL}}/assets/"
      - "{{BaseURL}}/files/"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - 'contains_any(body, "Directory listing for", "Index of /", "[To Parent Directory]", "Directory: /")'
          - 'contains_all(response, "Jetty", "jetty-dir.css")'
          - 'status_code == 200'
        condition: and
# digest: 4b0a004830460221009ad2fb5d280a1feea5076bff3d00228a7f14deca1c281df2ec9a3c81c46f3bd8022100d626a11051449805fa4b581646a24f1e19f7bd560e41c66624c5225818e58332:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_jetty-directory-listing-eclipse-jetty-directory-listing-enabled.yaml`](../../pocs/2026/2026_jetty-directory-listing-eclipse-jetty-directory-listing-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jetty-directory-listing.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/jetty-directory-listing.yaml
- https://pentest-tools.com/vulnerabilities-exploits/eclipse-jetty-directory-listing-enabled_28385
- https://s4e.io/tools/eclipse-jetty-directory-listing-enabled-detection-scanner
- https://stackoverflow.com/questions/7217969/how-to-disable-directory-listing-for-jettys-webappcontext
- https://webtide.com/indexing-listing-vulnerability-in-jetty/
- https://www.eclipse.org/lists/jetty-announce/msg00130.html
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2019-10246
- https://www.cvedetails.com/cve/CVE-2019-10246/
- https://javadoc.jetty.org/jetty-9/org/eclipse/jetty/servlet/DefaultServlet.html

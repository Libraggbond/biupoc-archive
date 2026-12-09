---
title: 'jsp-webshell: JSP Webshell - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: jsp webshell
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/webshell/jsp-webshell.yaml
biupoc_url: https://poc.biu.life/ti/dv346sRGWeKSQ4f0hJzALWHsht_-xJlT2RjepyVgUorJ5JsNC6qGe8gHZj660QrNrZgVC10
references:
- https://github.com/tennc/webshell/blob/master/fuzzdb-webshell/jsp/cmd.jsp
- https://onlinelibrary.wiley.com/doi/10.1155/2022/4315829
- https://medium.com/@m01e/jsp-webshell-cookbook-part-1-6836844ceee7
- https://sra.io/blog/a-smaller-better-jsp-web-shell/
- https://github.com/LaiKash/JSP-Reverse-and-Web-Shell
- https://www.tenable.com/plugins/nessus/87501
- https://github.com/respondiq/jsp-webshell-scanner
- https://github.com/LandGrey/webshell-detect-bypass/blob/master/webshell/jsp/Runtime-reflect-cmd.jsp
- http://tennc.github.io/webshell/
- https://research.splunk.com/web/2850c734-2d44-4431-8139-1a56f6f54c01/
---

# jsp-webshell: JSP Webshell - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dv346sRGWeKSQ4f0hJzALWHsht_-xJlT2RjepyVgUorJ5JsNC6qGe8gHZj660QrNrZgVC10) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：jsp webshell
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: jsp-webshell

info:
  name: JSP Webshell - Detect
  author: lu4nx
  severity: high
  reference:
    - https://github.com/tennc/webshell/tree/master/jsp
    - https://github.com/tennc/webshell/tree/master/jspx
    - https://www.rapid7.com/blog/post/2016/12/14/webshells-101/
  metadata:
    verified: true
  tags: jsp,java,jspx,webshell,file
file:
  - extensions:
      - jsp
      - java
      - jspx

    extractors:
      - type: regex
        regex:
          - '(?i)(ClassLoader|exec|eval|ProcessBuilder|getInputStream|loadClass|defineClass|URLClassLoader)\('
          - '(?i)cmd.exe'
          - '(?i)/bin/sh'
          - '(?i)/bin/bash'
          - '(?i)exeCmd'
# digest: 4b0a00483046022100abe333d331de99bb0b23602510721de627e66e5312a4b4d35a1c5d344cf9d4fb022100c948d7c8a9eddf5ee547f9b258c814df933f4752000e7de30471afa178bf1e9e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jsp-webshell-jsp-webshell-detect.yaml`](../../pocs/2025/2025_jsp-webshell-jsp-webshell-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/webshell/jsp-webshell.yaml
- https://github.com/tennc/webshell/blob/master/fuzzdb-webshell/jsp/cmd.jsp
- https://onlinelibrary.wiley.com/doi/10.1155/2022/4315829
- https://medium.com/@m01e/jsp-webshell-cookbook-part-1-6836844ceee7
- https://sra.io/blog/a-smaller-better-jsp-web-shell/
- https://github.com/LaiKash/JSP-Reverse-and-Web-Shell
- https://www.tenable.com/plugins/nessus/87501
- https://github.com/respondiq/jsp-webshell-scanner
- https://github.com/LandGrey/webshell-detect-bypass/blob/master/webshell/jsp/Runtime-reflect-cmd.jsp
- http://tennc.github.io/webshell/
- https://research.splunk.com/web/2850c734-2d44-4431-8139-1a56f6f54c01/

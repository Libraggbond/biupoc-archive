---
title: 'php-webshell: PHP Webshell - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: php-webshell
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/webshell/php-webshell.yaml
biupoc_url: https://poc.biu.life/ti/9wBKXXusG15Ru294NQlRcK5NZqgm3gBjRcfKHT1i5fx4Bfo3ghYOOlvByVwLDMS5yMI-z7c
references:
- https://www.huntress.com/threat-library/malware/php-webshell
- https://github.com/emposha/PHP-Shell-Detector
- https://www.crowdstrike.com/en-us/blog/advanced-web-shell-detection-and-prevention/
- https://medium.com/@p.matkovski/detection-of-php-web-shells-with-access-log-waf-and-audit-deamon-e798d4c95ec
- https://www.sciencedirect.com/science/article/abs/pii/S0167404824003547
- https://arxiv.org/html/2502.19257v1
- https://github.com/RootShelll/WebShell/blob/main/Web-PHP-Shell-Detector.php
- https://www.acunetix.com/blog/articles/detection-prevention-introduction-web-shells-part-5/
- https://github.com/Cyc1e183/PHP-Webshell-Dataset
- https://media.defense.gov/2020/Jun/09/2002313081/-1/-1/0/CSI-DETECT-AND-PREVENT-WEB-SHELL-MALWARE-20200422.PDF
- https://www.f5.com/labs/articles/web-shells-understanding-attackers-tools-and-techniques
- https://blog.gigamon.com/2022/09/28/investigating-web-shells/
---

# php-webshell: PHP Webshell - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9wBKXXusG15Ru294NQlRcK5NZqgm3gBjRcfKHT1i5fx4Bfo3ghYOOlvByVwLDMS5yMI-z7c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：php-webshell
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: php-webshell

info:
  name: PHP Webshell - Detect
  author: lu4nx
  severity: high
  reference:
    - https://github.com/tennc/webshell/tree/master/php
    - https://www.rapid7.com/blog/post/2016/12/14/webshells-101/
  metadata:
    verified: true
  tags: php,file,webshell
file:
  - extensions:
      - php

    extractors:
      - type: regex
        regex:
          - '(?i)\b(passthru|eval|exec|system|phpinfo|assert|call_user_func|call_user_func_array)\('
          - '(?i)cmd.exe'
          - '(?i)/bin/sh'
          - '(?i)/bin/bash'
          - '(?i)WScript.Shell'
          - '(?i)gzuncompress\(base64_decode\('
          - '\]\(\$_(GET|POST|COOKIE|REQUEST)\['
          - '(?i)new\s*(ReflectionFunction|ReflectionClass)'
          - '(?i)0x647261646e617473'
          - '65786563' # exec
          - '(?i)\$\w+\(\$_(GET|POST|COOKIE|REQUEST)'
          - '(?i)b4tm4n'
          - '(?i)cmdshell'
# digest: 4a0a00473045022053b30b36410a8bd945bb6cddbe41c581606ff0546892e9967244c157d5b3c539022100a6b83436b1aaf3eec049d06888e0077597bff1ac9115d05781b53a040824241c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_php-webshell-php-webshell-detect.yaml`](../../pocs/2025/2025_php-webshell-php-webshell-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/webshell/php-webshell.yaml
- https://www.huntress.com/threat-library/malware/php-webshell
- https://github.com/emposha/PHP-Shell-Detector
- https://www.crowdstrike.com/en-us/blog/advanced-web-shell-detection-and-prevention/
- https://medium.com/@p.matkovski/detection-of-php-web-shells-with-access-log-waf-and-audit-deamon-e798d4c95ec
- https://www.sciencedirect.com/science/article/abs/pii/S0167404824003547
- https://arxiv.org/html/2502.19257v1
- https://github.com/RootShelll/WebShell/blob/main/Web-PHP-Shell-Detector.php
- https://www.acunetix.com/blog/articles/detection-prevention-introduction-web-shells-part-5/
- https://github.com/Cyc1e183/PHP-Webshell-Dataset
- https://media.defense.gov/2020/Jun/09/2002313081/-1/-1/0/CSI-DETECT-AND-PREVENT-WEB-SHELL-MALWARE-20200422.PDF
- https://www.f5.com/labs/articles/web-shells-understanding-attackers-tools-and-techniques
- https://blog.gigamon.com/2022/09/28/investigating-web-shells/

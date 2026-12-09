---
title: 'joomla-config-dist-file: Joomla! Configuration File - Detect'
cve: ''
severity: 低危
type: ''
vendor: joomla
product: joomla-config-dist-file
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/joomla-config-dist-file.yaml
biupoc_url: https://poc.biu.life/ti/GCKralr4htGvY__sZeoShV34JqFkegZTW8wM6SMayizgf8Cz8zC7IcjZfXVp5YP3Ya4MkanOUJLo_RJ6F1CETsHnWUTAiB-27xBH-A
references:
- https://cve.imfht.com/poc_detail/fa6ae0ab63fc53686bdb00d006aa9d98a0c79eca
- https://www.fastcomet.com/tutorials/joomla/configuration-file
- https://docs.joomla.org/j3.x:global_configuration
- https://www.joomlashack.com/blog/joomla/guided-tour-your-joomla-configurationphp-file/
- https://forum.joomla.org/viewtopic.php?t=201983
- https://github.com/joomla/com_jed4/blob/main/configuration.php.dist
- https://www.inmotionhosting.com/support/edu/joomla/joomla-4/configuration-php/
- https://unihost.com/help/joomla-configuration-php-file/
- https://git.econ.unicen.edu.ar/mirror/joomla-cms/-/blob/3.3.5/installation/configuration.php-dist
- https://medium.com/@CN-0x/devvortex-htb-write-up-73b0100aa8d0
---

# joomla-config-dist-file: Joomla! Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GCKralr4htGvY__sZeoShV34JqFkegZTW8wM6SMayizgf8Cz8zC7IcjZfXVp5YP3Ya4MkanOUJLo_RJ6F1CETsHnWUTAiB-27xBH-A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：joomla-config-dist-file
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Joomla! configuration.php-dist file was detected.

## PoC

```yaml
id: joomla-config-dist-file

info:
  name: Joomla! Configuration File - Detect
  author: oppsec
  severity: low
  description: Joomla! configuration.php-dist file was detected.
  metadata:
    max-request: 1
  tags: config,exposure,joomla,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/configuration.php-dist"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Joomla"
          - "JConfig"
          - "@package"
        condition: and

      - type: word
        words:
          - "text/plain"
        part: header

      - type: status
        status:
          - 200
# digest: 4a0a00473045022005e0497f7a05c9b64579e7b2b4eed0efbe463c6c1fb54131802879382a661a34022100dd3f783d24611dc9ea9a56c167673aaa426c0ee2f251ec9a4e722cdb3b135053:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_joomla-config-dist-file-joomla-configuration-file-detect.yaml`](../../pocs/2025/2025_joomla-config-dist-file-joomla-configuration-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/joomla-config-dist-file.yaml
- https://cve.imfht.com/poc_detail/fa6ae0ab63fc53686bdb00d006aa9d98a0c79eca
- https://www.fastcomet.com/tutorials/joomla/configuration-file
- https://docs.joomla.org/j3.x:global_configuration
- https://www.joomlashack.com/blog/joomla/guided-tour-your-joomla-configurationphp-file/
- https://forum.joomla.org/viewtopic.php?t=201983
- https://github.com/joomla/com_jed4/blob/main/configuration.php.dist
- https://www.inmotionhosting.com/support/edu/joomla/joomla-4/configuration-php/
- https://unihost.com/help/joomla-configuration-php-file/
- https://git.econ.unicen.edu.ar/mirror/joomla-cms/-/blob/3.3.5/installation/configuration.php-dist
- https://medium.com/@CN-0x/devvortex-htb-write-up-73b0100aa8d0

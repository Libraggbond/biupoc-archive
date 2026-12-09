---
title: RZK Fortilogger /SaveUploadedHotspotLogoFile 路径存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: fortilogger
product: FortiLogger
published: '2023-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mWEeqCGoIQSau01fOhhHqNQfA_Szt8W5XU0hER9dH3VSldBfBLQNvQF0jafh3XyapHkf47WYbTsNqtVUvx-CjGyTVrhWKbDwfi8TuCKpz3i6cRByhdvebZS30Le-GkQ6MGoD105CivRGi3c1
references:
- https://nvd.nist.gov/vuln/detail/CVE-2021-3378
- https://github.com/erberkan/fortilogger_arbitrary_fileupload
- https://erberkan.github.io/2021/cve-2021-3378/
- https://www.exploit-db.com/exploits/49600
- http://packetstormsecurity.com/files/161601/FortiLogger-4.4.2.2-Arbitrary-File-Upload.html
- https://beaglesecurity.com/blog/vulnerability/fortiLogger-unauthenticated-arbitrary-file-upload.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2021/CVE-2021-3378.yaml
- https://cn-sec.com/archives/368756.html
---

# RZK Fortilogger /SaveUploadedHotspotLogoFile 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mWEeqCGoIQSau01fOhhHqNQfA_Szt8W5XU0hER9dH3VSldBfBLQNvQF0jafh3XyapHkf47WYbTsNqtVUvx-CjGyTVrhWKbDwfi8TuCKpz3i6cRByhdvebZS30Le-GkQ6MGoD105CivRGi3c1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：FortiLogger
- **收录日期**：2023-03-13
- **PoC 状态**：Not yet public

## 描述

RZK Fortilogger是土耳其RZK公司的一个可为Windows系统上FortiGate防火墙进行即时状态跟踪，日志记录，搜索/过滤，报告和热点等功能的建站系统。 FortiLogger 4.4.2.2 存在安全漏洞，该漏洞源于受任意文件上传的影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2021-3378
- https://github.com/erberkan/fortilogger_arbitrary_fileupload
- https://erberkan.github.io/2021/cve-2021-3378/
- https://www.exploit-db.com/exploits/49600
- http://packetstormsecurity.com/files/161601/FortiLogger-4.4.2.2-Arbitrary-File-Upload.html
- https://beaglesecurity.com/blog/vulnerability/fortiLogger-unauthenticated-arbitrary-file-upload.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2021/CVE-2021-3378.yaml
- https://cn-sec.com/archives/368756.html

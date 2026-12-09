---
title: Artica Pandora FMS upload_head_image.php 任意文件上传漏洞
cve: ''
severity: 严重
type: 逻辑漏洞
vendor: ''
product: Artica Pandora FMS
published: '2021-06-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MsJRL46rtX-yQMoZ7jZlLObt7q3xQ0E7yBM0dbuC1b7UV9-sK1FV2_7KLIoQEAtZ0vkO5UXpLnV5kUtdQ89vwhRUkmXLMU_fy2XC1wZI_2cTOKod1lqPPoOX
references:
- https://github.com/gobysec/GobyVuls/blob/master/PandoraFMS_upload_head_image.php_Arbitrary_File_Upload_Vulnerability.md
- https://www.nsfocus.net/vulndb/90103
- https://3sjay.github.io/2023/01/06/pandoraFMS-Pre-Auth-RCE.html
- https://www.ddpoc.com/DVB-2023-4624.html
- https://pandorafms.com/en/release-notes/pandora-fms-ng-772-lts-renaissance/
- https://vuldb.com/vuln/237728
- https://www.sentinelone.com/vulnerability-database/cve-2020-5844/
- https://www.coresecurity.com/core-labs/advisories/pandora-fms-community-multiple-vulnerabilities
- https://pandorafms.com/en/security/common-vulnerabilities-and-exposures/
---

# Artica Pandora FMS upload_head_image.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MsJRL46rtX-yQMoZ7jZlLObt7q3xQ0E7yBM0dbuC1b7UV9-sK1FV2_7KLIoQEAtZ0vkO5UXpLnV5kUtdQ89vwhRUkmXLMU_fy2XC1wZI_2cTOKod1lqPPoOX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：逻辑漏洞
- **影响产品**：Artica Pandora FMS
- **收录日期**：2021-06-26
- **PoC 状态**：Not yet public

## 描述

PandoraFMS是美国pandorafms的一个应用软件。提供一个监控功能。 PandoraFMS 存在安全漏洞，该漏洞源于PandoraFMS <=7.54允许任意文件上传。攻击者可利用该漏洞通过文件管理器远程执行命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/gobysec/GobyVuls/blob/master/PandoraFMS_upload_head_image.php_Arbitrary_File_Upload_Vulnerability.md
- https://www.nsfocus.net/vulndb/90103
- https://3sjay.github.io/2023/01/06/pandoraFMS-Pre-Auth-RCE.html
- https://www.ddpoc.com/DVB-2023-4624.html
- https://pandorafms.com/en/release-notes/pandora-fms-ng-772-lts-renaissance/
- https://vuldb.com/vuln/237728
- https://www.sentinelone.com/vulnerability-database/cve-2020-5844/
- https://www.coresecurity.com/core-labs/advisories/pandora-fms-community-multiple-vulnerabilities
- https://pandorafms.com/en/security/common-vulnerabilities-and-exposures/

---
title: Coppermine galleries 任意文件上传漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Coppermine galleries
published: '2006-05-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Fcn1QCfk-IMu_BZFoSJjR-1v1QtRtIOW1596ssFIcsUioj1FLWxrv8fRVeR2XZQ94_ez54OjtpI4XItLvlbrE9QRGiEXqI52
references:
- https://security.zone.ci/aliyun/ali_nonvd/293817.html
- https://avd.aliyun.com/detail?id=AVD-2023-53868
- https://www.cnvd.org.cn/flaw/show/CNVD-2009-0523
- https://cve.scap.org.cn/vulnerability/VHN-340935
- https://zone.ci/aliyun/ali_nonvd/283682.html
- https://www.cvelogic.com/cve/CVE-2023-53868
- https://www.vulncheck.com/advisories/coppermine-gallery-remote-code-execution-via-plugin-upload
- https://nvd.nist.gov/vuln/detail/CVE-2023-53868
- https://www.exploit-db.com/exploits/22473
- https://vuldb.com/vuln/21807
- https://www.cnvd.org.cn/flaw/typeResult?typeId=28&max=20&offset=96160
---

# Coppermine galleries 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Fcn1QCfk-IMu_BZFoSJjR-1v1QtRtIOW1596ssFIcsUioj1FLWxrv8fRVeR2XZQ94_ez54OjtpI4XItLvlbrE9QRGiEXqI52) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Coppermine galleries
- **收录日期**：2006-05-23
- **PoC 状态**：Not yet public

## 描述

Coppermine galleries 1.4.6之前版本在装有mod_mime的Apache上运行时，远程攻击者通过带有多个扩展名的文件名上传任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.zone.ci/aliyun/ali_nonvd/293817.html
- https://avd.aliyun.com/detail?id=AVD-2023-53868
- https://www.cnvd.org.cn/flaw/show/CNVD-2009-0523
- https://cve.scap.org.cn/vulnerability/VHN-340935
- https://zone.ci/aliyun/ali_nonvd/283682.html
- https://www.cvelogic.com/cve/CVE-2023-53868
- https://www.vulncheck.com/advisories/coppermine-gallery-remote-code-execution-via-plugin-upload
- https://nvd.nist.gov/vuln/detail/CVE-2023-53868
- https://www.exploit-db.com/exploits/22473
- https://vuldb.com/vuln/21807
- https://www.cnvd.org.cn/flaw/typeResult?typeId=28&max=20&offset=96160

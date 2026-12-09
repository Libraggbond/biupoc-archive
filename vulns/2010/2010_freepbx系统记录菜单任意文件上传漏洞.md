---
title: FreePBX系统记录菜单任意文件上传漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: sangoma
product: FreePBX
published: '2010-09-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Lx60S6q35Udtc06MoTzbsqLtDkVA9VcIEFPACiSdxa_TLKMoI2O7fx_5l0UNtTgAL595BTmK1WHNkUGsos2xp5hZgqUjBkdZJcYhYw
references:
- http://zone.ci/vulns/ys/310586.html
- https://www.gm7.org/archives/19001
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-48101
- https://nvd.nist.gov/vuln/detail/CVE-2025-61678
- https://github.com/FreePBX/security-reporting/security/advisories/GHSA-7p8x-8m3m-58j9
- https://www.exploit-db.com/exploits/15098
- https://www.fortiguard.com/encyclopedia/ips/24899/freepbx-recording-interface-file-upload-code-execution
- https://thehackernews.com/2025/12/freepbx-authentication-bypass-exposed.html
- https://www.cnvd.org.cn/patchInfo/listResult?max=20&offset=130500
---

# FreePBX系统记录菜单任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Lx60S6q35Udtc06MoTzbsqLtDkVA9VcIEFPACiSdxa_TLKMoI2O7fx_5l0UNtTgAL595BTmK1WHNkUGsos2xp5hZgqUjBkdZJcYhYw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：FreePBX
- **收录日期**：2010-09-29
- **PoC 状态**：Not yet public

## 描述

FreePBX是IP电话工具Asterisk的标准化实现，可提供Web配置界面和其他工具。 FreePBX 2.8.0以及更早版本中的configuration接口中的System Recordings组件中的page.recordings.php文件中存在目录遍历漏洞。远程认证管理员可以借助admin/config.php文件的usersnum参数中的".."(点点)操作符创建任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://zone.ci/vulns/ys/310586.html
- https://www.gm7.org/archives/19001
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-48101
- https://nvd.nist.gov/vuln/detail/CVE-2025-61678
- https://github.com/FreePBX/security-reporting/security/advisories/GHSA-7p8x-8m3m-58j9
- https://www.exploit-db.com/exploits/15098
- https://www.fortiguard.com/encyclopedia/ips/24899/freepbx-recording-interface-file-upload-code-execution
- https://thehackernews.com/2025/12/freepbx-authentication-bypass-exposed.html
- https://www.cnvd.org.cn/patchInfo/listResult?max=20&offset=130500

---
title: Mambo MOStlyCE Module Image Manager Utility任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Mambo
published: '2009-09-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ajFkjVbbVNYufhejWwtEeqD3R6rRiB8723uHdOdjyWJV6ltZ_iYBCIvZ8n1matEthlgsRysMstYJunTEkBL3_ajUa_ZXR7ArMi4aaI16q1QMXG2BKJAnRju2v04
references:
- https://www.exploit-db.com/exploits/31068
- https://cve.imfht.com/detail/CVE-2008-7215
- https://www.vapidlabs.com/advisory.php?v=75
- https://cve.akaoma.com/cve-2008-7215
- https://vulmon.com/searchpage?q=Mambo-foundation%20Mambo%204.6.3&scoretype=vmscore
- https://cxsecurity.com/cveshow/CVE-2008-7215/
- https://www.securityfocus.com/bid/27472/info
---

# Mambo MOStlyCE Module Image Manager Utility任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ajFkjVbbVNYufhejWwtEeqD3R6rRiB8723uHdOdjyWJV6ltZ_iYBCIvZ8n1matEthlgsRysMstYJunTEkBL3_ajUa_ZXR7ArMi4aaI16q1QMXG2BKJAnRju2v04) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Mambo
- **收录日期**：2009-09-12
- **PoC 状态**：Not yet public

## 描述

MOStlyCE 2.4版本之前的版本的图像管理器,当在Mambo 4.6.3版本及其早期版本中运行时,远程攻击者可以借助一个FileUpload指令中的修改过的file[NewFile][name], file[NewFile][tmp_name]和file[NewFile][size]参数，且这些参数被用来在is_uploaded_file核查失败时修改$_FILES中的对等自变量，以重命名任意文件并造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/31068
- https://cve.imfht.com/detail/CVE-2008-7215
- https://www.vapidlabs.com/advisory.php?v=75
- https://cve.akaoma.com/cve-2008-7215
- https://vulmon.com/searchpage?q=Mambo-foundation%20Mambo%204.6.3&scoretype=vmscore
- https://cxsecurity.com/cveshow/CVE-2008-7215/
- https://www.securityfocus.com/bid/27472/info

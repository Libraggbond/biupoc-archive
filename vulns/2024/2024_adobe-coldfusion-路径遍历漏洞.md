---
title: Adobe ColdFusion 路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: adobe
product: Adobe ColdFusion
published: '2024-12-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/s_bsqCfx-12v4BkVr-d2dFDo4PKwplM6E_YickbknUFlx29cRkgM72iaFsRL9bSLrOVztFT0dJpqCTlo
references:
- https://www.secrss.com/articles/73937
- https://nic.cczu.edu.cn/2024/1231/c1305a382848/page.htm
- https://developer.cloud.tencent.com/article/2549736
- https://stack.chaitin.com/vuldb/detail/6229ca67-2868-423d-a9c6-46c5484d654d
- https://www.cnvd.org.cn/patchInfo/show/652671
- https://www.venustech.com.cn/new_type/aqtg/20241224/28229.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-53961
- https://helpx.adobe.com/security/products/coldfusion/apsb25-93.html
- https://www.sentinelone.com/vulnerability-database/cve-2024-53961/
- https://www.ibm.com/think/x-force/fysa-adobe-cold-fusion-path-traversal-vulnerability
- https://www.exploit-db.com/exploits/14641
- https://helpx.adobe.com/cn/security/products/coldfusion/apsb22-44.html
---

# Adobe ColdFusion 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/s_bsqCfx-12v4BkVr-d2dFDo4PKwplM6E_YickbknUFlx29cRkgM72iaFsRL9bSLrOVztFT0dJpqCTlo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Adobe ColdFusion
- **收录日期**：2024-12-25
- **PoC 状态**：Not yet public

## 描述

Adobe ColdFusion是美国奥多比（Adobe）公司的一套快速应用程序开发平台。该平台包括集成开发环境和脚本语言。 Adobe ColdFusion 2023.11及之前的2023.x版本、2021.17及之前的2021.x版本存在路径遍历漏洞，该漏洞源于受到路径遍历漏洞的影响，可能导致任意文件系统读取。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secrss.com/articles/73937
- https://nic.cczu.edu.cn/2024/1231/c1305a382848/page.htm
- https://developer.cloud.tencent.com/article/2549736
- https://stack.chaitin.com/vuldb/detail/6229ca67-2868-423d-a9c6-46c5484d654d
- https://www.cnvd.org.cn/patchInfo/show/652671
- https://www.venustech.com.cn/new_type/aqtg/20241224/28229.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-53961
- https://helpx.adobe.com/security/products/coldfusion/apsb25-93.html
- https://www.sentinelone.com/vulnerability-database/cve-2024-53961/
- https://www.ibm.com/think/x-force/fysa-adobe-cold-fusion-path-traversal-vulnerability
- https://www.exploit-db.com/exploits/14641
- https://helpx.adobe.com/cn/security/products/coldfusion/apsb22-44.html

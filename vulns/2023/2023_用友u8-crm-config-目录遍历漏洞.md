---
title: 用友U8+ CRM /config/ 目录遍历漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: 用友
product: U8+ CRM
published: '2023-10-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/L76YS6a8jPpUPi1bxu71Viyx6YqLbvLS0EF1GCyPFLx_cj42BhxRU0sGLBWOiCrIOSTmfKdumSFSj04_dc-12PmTwb8
references:
- https://lmboke.com/archives/yong-you-u8-crmmu-lu-bian-li-lou-dong
- https://github.com/novysodope/fupo_for_yonyou
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-26308
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20U8%20CRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20getemaildata.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/3234745.html
- https://cn-sec.com/archives/3223205.html
---

# 用友U8+ CRM /config/ 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/L76YS6a8jPpUPi1bxu71Viyx6YqLbvLS0EF1GCyPFLx_cj42BhxRU0sGLBWOiCrIOSTmfKdumSFSj04_dc-12PmTwb8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：U8+ CRM
- **收录日期**：2023-10-11
- **PoC 状态**：Not yet public

## 描述

用友U8+CRM存在目录遍历漏洞，攻击者可利用该漏洞获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://lmboke.com/archives/yong-you-u8-crmmu-lu-bian-li-lou-dong
- https://github.com/novysodope/fupo_for_yonyou
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-26308
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20U8%20CRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20getemaildata.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/3234745.html
- https://cn-sec.com/archives/3223205.html

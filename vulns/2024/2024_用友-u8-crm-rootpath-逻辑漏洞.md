---
title: 用友 U8 CRM rootpath 逻辑漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: 用友
product: 用友U8+
published: '2024-04-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NmKgHQz9SI5-R6AnJrYyI7S1W3U2dfp_izZ8nI1nhpyoZ-uChaG5R8GalDzD8q0snxlMR4eSBX32h0BZ
references:
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8BU8-CRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fdownloadfile.php%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-26308
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20U8%20CRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20getemaildata.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8BCRM%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E9%80%BB%E8%BE%91%E6%BC%8F%E6%B4%9E%E7%9B%B4%E6%8E%A5%E7%99%BB%E5%BD%95%E5%90%8E%E5%8F%B0.md
- https://cn-sec.com/archives/2363384.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://avd.aliyun.com/detail?id=AVD-2025-1775852
- https://www.cnblogs.com/kalixcn/p/18081481
---

# 用友 U8 CRM rootpath 逻辑漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NmKgHQz9SI5-R6AnJrYyI7S1W3U2dfp_izZ8nI1nhpyoZ-uChaG5R8GalDzD8q0snxlMR4eSBX32h0BZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：用友U8+
- **收录日期**：2024-04-18
- **PoC 状态**：Not yet public

## 描述

用友 U8 CRM rootpath 存在逻辑漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8BU8-CRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fdownloadfile.php%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-26308
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20U8%20CRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20getemaildata.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8BCRM%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E9%80%BB%E8%BE%91%E6%BC%8F%E6%B4%9E%E7%9B%B4%E6%8E%A5%E7%99%BB%E5%BD%95%E5%90%8E%E5%8F%B0.md
- https://cn-sec.com/archives/2363384.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://avd.aliyun.com/detail?id=AVD-2025-1775852
- https://www.cnblogs.com/kalixcn/p/18081481

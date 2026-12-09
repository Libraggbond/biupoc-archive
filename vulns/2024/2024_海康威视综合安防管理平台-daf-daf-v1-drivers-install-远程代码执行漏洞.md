---
title: 海康威视综合安防管理平台 /daf/daf/v1/drivers/install 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 海康威视
product: 海康威视综合安防管理平台
published: '2024-07-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/meOpMJHHEMD_WZcDqMGTBdgWPazX0hG_ktpZZDhQhUH3VIgGH5LXtr92RGbIA0KkwwcN0orOOjNZ8f1OWPRE9RKvqQ6yib38BTkTbUM5zjJx77O2L7HGCC8FCe8y1D1Gr2COgaIpc6G_neM35dVz1dIf-6I
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0keepAlive%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2025-01/
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%89%8D%E5%8F%B0RCE.md
- https://zhuanlan.zhihu.com/p/625211126
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-16049
- https://blog.csdn.net/xiayu729100940/article/details/139810232
- https://nvd.nist.gov/vuln/detail/CVE-2025-34067
- https://stack.chaitin.com/vuldb/detail/0467826f-4eee-4e33-9933-dd2fa609cc9f
- https://github.com/PeiQi0/PeiQi-WIKI-Book/blob/main/docs/wiki/iot/HIKVISION/HIKVISION%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20applyCT%20Fastjson%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.anquanke.com/post/id/309466
---

# 海康威视综合安防管理平台 /daf/daf/v1/drivers/install 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/meOpMJHHEMD_WZcDqMGTBdgWPazX0hG_ktpZZDhQhUH3VIgGH5LXtr92RGbIA0KkwwcN0orOOjNZ8f1OWPRE9RKvqQ6yib38BTkTbUM5zjJx77O2L7HGCC8FCe8y1D1Gr2COgaIpc6G_neM35dVz1dIf-6I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：海康威视综合安防管理平台
- **收录日期**：2024-07-23
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0keepAlive%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2025-01/
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%89%8D%E5%8F%B0RCE.md
- https://zhuanlan.zhihu.com/p/625211126
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-16049
- https://blog.csdn.net/xiayu729100940/article/details/139810232
- https://nvd.nist.gov/vuln/detail/CVE-2025-34067
- https://stack.chaitin.com/vuldb/detail/0467826f-4eee-4e33-9933-dd2fa609cc9f
- https://github.com/PeiQi0/PeiQi-WIKI-Book/blob/main/docs/wiki/iot/HIKVISION/HIKVISION%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20applyCT%20Fastjson%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.anquanke.com/post/id/309466

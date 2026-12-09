---
title: 海康威视综合安防管理平台 licenseExpire.do 远程命令注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: 海康威视
product: 海康威视综合安防管理平台
published: '2024-07-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CRsrFzpQ5EJgQVYMUKM7vrBHslfr_XSeqPNIiweIl3m-Yf4NTLU3rFczma12CaUXimCAbmKvKKqzFnRH8BKQrbf7P67lAbcxxkN8O9I3ebH_YZV8RZElgtOpZOg9RwEfhsuQKkUqGEtO
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0licenseExpire%E5%AD%98%E5%9C%A8%E5%89%8D%E5%8F%B0%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/wy876-POC/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0licenseExpire%E5%AD%98%E5%9C%A8%E5%89%8D%E5%8F%B0%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3010633.html
- https://wiki.tntsec.com/docs/bug/iot/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8licenseExpire.do%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2025-01/
- https://www.ddpoc.com/DVB-2024-7539.html
- https://blog.csdn.net/xiayu729100940/article/details/139810232
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://cn-sec.com/archives/3026523.html
- https://zhuanlan.zhihu.com/p/625211126
---

# 海康威视综合安防管理平台 licenseExpire.do 远程命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CRsrFzpQ5EJgQVYMUKM7vrBHslfr_XSeqPNIiweIl3m-Yf4NTLU3rFczma12CaUXimCAbmKvKKqzFnRH8BKQrbf7P67lAbcxxkN8O9I3ebH_YZV8RZElgtOpZOg9RwEfhsuQKkUqGEtO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：海康威视综合安防管理平台
- **收录日期**：2024-07-30
- **PoC 状态**：Not yet public

## 描述

海康威视综合安防管理平台存在命令注入执行漏洞，此漏洞是程序对用户输入licenseExpire.do的数据缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0licenseExpire%E5%AD%98%E5%9C%A8%E5%89%8D%E5%8F%B0%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/wy876-POC/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0licenseExpire%E5%AD%98%E5%9C%A8%E5%89%8D%E5%8F%B0%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3010633.html
- https://wiki.tntsec.com/docs/bug/iot/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8licenseExpire.do%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2025-01/
- https://www.ddpoc.com/DVB-2024-7539.html
- https://blog.csdn.net/xiayu729100940/article/details/139810232
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://cn-sec.com/archives/3026523.html
- https://zhuanlan.zhihu.com/p/625211126

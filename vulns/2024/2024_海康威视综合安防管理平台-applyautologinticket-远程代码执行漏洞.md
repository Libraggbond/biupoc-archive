---
title: 海康威视综合安防管理平台 applyAutoLoginTicket 远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: 海康威视
product: 海康威视综合安防管理平台
published: '2024-06-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Su3fQ_ZEiCn3fMN9mJWCjOCpVCq-FW4GInYx6JwZjj1ji1Rtw-PvOrYcEJUCVfTA5pevEou8sLKVJf4nbA6bko1RjU_CODchPOTCJ8yu0RESQulkS2Bs8Am56e8xwxnkZtkrEKoX1d2jV_FWqw
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0applyAutoLoginTicket%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7241.html
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2025-01/
- https://blog.csdn.net/xiayu729100940/article/details/139810232
- https://zhuanlan.zhihu.com/p/625211126
- https://stack.chaitin.com/vuldb/detail/0467826f-4eee-4e33-9933-dd2fa609cc9f
- http://www.x14hack.com/?id=442
- https://github.com/MInggongK/Hikvision-
- https://cn-sec.com/archives/2825433.html
- https://cn-sec.com/archives/3878546.html
- https://wiki.tntsec.com/docs/bug/iot/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md
---

# 海康威视综合安防管理平台 applyAutoLoginTicket 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Su3fQ_ZEiCn3fMN9mJWCjOCpVCq-FW4GInYx6JwZjj1ji1Rtw-PvOrYcEJUCVfTA5pevEou8sLKVJf4nbA6bko1RjU_CODchPOTCJ8yu0RESQulkS2Bs8Am56e8xwxnkZtkrEKoX1d2jV_FWqw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：海康威视综合安防管理平台
- **收录日期**：2024-06-28
- **PoC 状态**：Not yet public

## 描述

海康威视综合安防管理平台存在远程代码执行漏洞，此漏洞是程序对用户输入applyAutoLoginTicket的数据缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0applyAutoLoginTicket%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7241.html
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2025-01/
- https://blog.csdn.net/xiayu729100940/article/details/139810232
- https://zhuanlan.zhihu.com/p/625211126
- https://stack.chaitin.com/vuldb/detail/0467826f-4eee-4e33-9933-dd2fa609cc9f
- http://www.x14hack.com/?id=442
- https://github.com/MInggongK/Hikvision-
- https://cn-sec.com/archives/2825433.html
- https://cn-sec.com/archives/3878546.html
- https://wiki.tntsec.com/docs/bug/iot/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md

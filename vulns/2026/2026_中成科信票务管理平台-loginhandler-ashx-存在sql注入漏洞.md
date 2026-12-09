---
title: 中成科信票务管理平台 /LoginHandler.ashx 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 中成科信票务管理平台
published: '2026-05-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iI7fJ-ZmqpLkMM49T8yZi1z_VC4RraCda0pTkm2Kqbtie1qbd5c9voyIpowCZrc0fuOPr53DmsCA8KqRFzSAjMIKKPIUZq2lwCeYOzTs9QNiNSrWUtXzMSP_OMzHWVtQB0w
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FTicketManager.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2739173.html
- https://blog.csdn.net/m0_62828084/article/details/145543385
- https://www.ddpoc.com/DVB-2024-7188.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FSeatMapHandler.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 中成科信票务管理平台 /LoginHandler.ashx 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iI7fJ-ZmqpLkMM49T8yZi1z_VC4RraCda0pTkm2Kqbtie1qbd5c9voyIpowCZrc0fuOPr53DmsCA8KqRFzSAjMIKKPIUZq2lwCeYOzTs9QNiNSrWUtXzMSP_OMzHWVtQB0w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：中成科信票务管理平台
- **收录日期**：2026-05-28
- **PoC 状态**：Not yet public

## 描述

中成科信票务管理平台 /LoginHandler.ashx存在SQL注入漏洞，未经授权的攻击者可以通过该漏洞对数据库发起注入攻击，获取数据库中的敏感数据，造成数据泄露

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FTicketManager.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2739173.html
- https://blog.csdn.net/m0_62828084/article/details/145543385
- https://www.ddpoc.com/DVB-2024-7188.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FSeatMapHandler.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555

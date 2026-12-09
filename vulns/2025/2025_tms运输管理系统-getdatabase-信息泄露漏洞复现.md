---
title: TMS运输管理系统 GetDataBase 信息泄露漏洞复现
cve: ''
severity: 低危
type: 信息泄漏
vendor: ''
product: TMS运输管理系统
published: '2025-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o4xd_avZQ8WfZL4162noTw-aOG43KPTqHzCEUH8uTcmps4znxn4EV6nKV_zgyVnmOTS4RP1rpr7MaOe1xbCgbCwh2IKL4ZHdey0ts45ZaEucImQBSA
references:
- https://www.ddpoc.com/DVB-2025-8685.html
- https://www.cnblogs.com/0neOr2eR0/p/18715107
- https://cn-sec.com/archives/3581518.html
- https://blog.csdn.net/ZeroDay001/article/details/144893917
- https://axsec.blog.csdn.net/article/details/144858754
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%97%B6%E7%A9%BA%E7%89%A9%E6%B5%81%E8%BF%90%E8%BE%93%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%97%B6%E7%A9%BA%E7%89%A9%E6%B5%81%E8%BF%90%E8%BE%93%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8675.html
- https://www.tutusec.com/1300.html
---

# TMS运输管理系统 GetDataBase 信息泄露漏洞复现

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o4xd_avZQ8WfZL4162noTw-aOG43KPTqHzCEUH8uTcmps4znxn4EV6nKV_zgyVnmOTS4RP1rpr7MaOe1xbCgbCwh2IKL4ZHdey0ts45ZaEucImQBSA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：TMS运输管理系统
- **收录日期**：2025-01-03
- **PoC 状态**：Not yet public

## 描述

郑州时空 — 企业数智化整体解决方案服务商，郑州时空成立于2002年，公司20多年来一直专注于以数字化、智能化推动企业进步，是国内领先的企业数智化整体解决方案服务商。 郑州时空-TMS运输管理系统GetDataBase 接口存在信息泄露漏洞，未经身份验证攻击者可通过该漏洞读取系统内部数据库文件，泄露账号密码等重要凭证，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8685.html
- https://www.cnblogs.com/0neOr2eR0/p/18715107
- https://cn-sec.com/archives/3581518.html
- https://blog.csdn.net/ZeroDay001/article/details/144893917
- https://axsec.blog.csdn.net/article/details/144858754
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%97%B6%E7%A9%BA%E7%89%A9%E6%B5%81%E8%BF%90%E8%BE%93%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%97%B6%E7%A9%BA%E7%89%A9%E6%B5%81%E8%BF%90%E8%BE%93%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8675.html
- https://www.tutusec.com/1300.html

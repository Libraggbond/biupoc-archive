---
title: 指挥调度管理平台uploadgps.php存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 指挥调度管理平台
published: '2025-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jwqDHpfKu1yMyQ88U3QW8gyVBoAw5UwZLy9ZLL3ZmKtxhbK6rPQaGS4IRHRzsPKspyVskgzW_Ltf10JZlImuEGyWNXJwH24Y-A60XdpwhKIHMgbx3w
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E6%8C%87%E6%8C%A5%E8%B0%83%E5%BA%A6%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0uploadgps.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2908226.html
- https://www.ddpoc.com/DVB-2025-9694.html
- https://blog.csdn.net/qq_39894062/article/details/137023711
- https://cn-sec.com/archives/2413742.html
---

# 指挥调度管理平台uploadgps.php存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jwqDHpfKu1yMyQ88U3QW8gyVBoAw5UwZLy9ZLL3ZmKtxhbK6rPQaGS4IRHRzsPKspyVskgzW_Ltf10JZlImuEGyWNXJwH24Y-A60XdpwhKIHMgbx3w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：指挥调度管理平台
- **收录日期**：2025-07-19
- **PoC 状态**：Not yet public

## 描述

指挥调度管理平台uploadgps.php存在SQL注入漏洞，攻击者可以构造恶意sql语句并执行，获取数据库敏感信息以及权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E6%8C%87%E6%8C%A5%E8%B0%83%E5%BA%A6%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0uploadgps.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2908226.html
- https://www.ddpoc.com/DVB-2025-9694.html
- https://blog.csdn.net/qq_39894062/article/details/137023711
- https://cn-sec.com/archives/2413742.html

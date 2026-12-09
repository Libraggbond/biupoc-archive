---
title: 科汛新职教网校系统 /Webapi/Common/checkPayStatus 命令执行漏洞
cve: ''
severity: 严重
type: AI,HW-2025,命令执行
vendor: ''
product: 科汛新职教网校系统
published: '2025-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/maKLK02QVWRhdD_MLXv2SYKCy1iYxzaoL46VrhBYp6kVFALB2ecsuVQit0BlBXPmTPEcsOMYVv8c6iFgHuOVYFcp-_BoZ5mHCPfSd6yxuAEJ7TRxPI1ueIkM3El46WxVrHbhLeCkOA
references:
- https://nosec.org/m/share/5900.html
- https://www.gm7.org/archives/28830
- https://ddpoc.com/DVB-2025-9699.html
- https://cn-sec.com/archives/4314624.html
- https://blog.csdn.net/user_hs/article/details/144820920
---

# 科汛新职教网校系统 /Webapi/Common/checkPayStatus 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/maKLK02QVWRhdD_MLXv2SYKCy1iYxzaoL46VrhBYp6kVFALB2ecsuVQit0BlBXPmTPEcsOMYVv8c6iFgHuOVYFcp-_BoZ5mHCPfSd6yxuAEJ7TRxPI1ueIkM3El46WxVrHbhLeCkOA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：AI,HW-2025,命令执行
- **影响产品**：科汛新职教网校系统
- **收录日期**：2025-07-19
- **PoC 状态**：Not yet public

## 描述

科汛新职教网校系统的 /Webapi/Common/checkPayStatus 接口存在命令执行漏洞。攻击者通过在 payorderid 或 apptoken 参数中注入恶意 SQL 命令（如 exec xp_cmdshell），即可在服务器上执行任意系统命令。这是由于系统未对用户输入进行充分验证，导致攻击者能完全控制受影响的服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5900.html
- https://www.gm7.org/archives/28830
- https://ddpoc.com/DVB-2025-9699.html
- https://cn-sec.com/archives/4314624.html
- https://blog.csdn.net/user_hs/article/details/144820920

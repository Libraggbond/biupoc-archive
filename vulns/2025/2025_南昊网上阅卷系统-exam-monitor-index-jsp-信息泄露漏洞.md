---
title: 南昊网上阅卷系统 /exam/monitor/index.jsp 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露,HW-2025
vendor: ''
product: 南昊网上阅卷系统
published: '2025-07-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Z_G_NYEaQ2CGVDDAT0Rkk5JsPb-ImtIBcNV5O1bsB1PS4ID0HBZfiIoBy0b_JInim7LDdQVHqb6ckl5ejAV1-r-MmAWVD0V-_HN0LGdBrG4OUqQLQ4qXPayCPJRKGA
references:
- https://www.gm7.org/archives/14109
- https://cn-sec.com/archives/4753026.html
- https://nosec.org/m/share/5896.html
- https://www.ddpoc.com/DVB-2025-9615.html
- https://cn-sec.com/archives/4234043.html
- https://cn-sec.com/archives/4326423.html
---

# 南昊网上阅卷系统 /exam/monitor/index.jsp 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z_G_NYEaQ2CGVDDAT0Rkk5JsPb-ImtIBcNV5O1bsB1PS4ID0HBZfiIoBy0b_JInim7LDdQVHqb6ckl5ejAV1-r-MmAWVD0V-_HN0LGdBrG4OUqQLQ4qXPayCPJRKGA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露,HW-2025
- **影响产品**：南昊网上阅卷系统
- **收录日期**：2025-07-15
- **PoC 状态**：Not yet public

## 描述

南昊网上阅卷系统是一款专为教育机构设计的在线阅卷系统，提供高效的考试管理和阅卷功能。系统的 /exam/monitor/index.jsp 接口存在信息泄露漏洞，未经身份验证的攻击者可以通过该接口获取系统敏感信息，可能导致用户隐私泄露及系统安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/14109
- https://cn-sec.com/archives/4753026.html
- https://nosec.org/m/share/5896.html
- https://www.ddpoc.com/DVB-2025-9615.html
- https://cn-sec.com/archives/4234043.html
- https://cn-sec.com/archives/4326423.html

---
title: 海康威视 远程视频监控管理系统 /config.ini 数据库信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄漏
vendor: 海康威视
product: 海康威视
published: '2021-05-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bFiHCBqx1_z-I-fpUsHL-5Y5PUXTjnrq2mvkneaIMUC-kPMxAZsmorAUkWnAGj62xki2IN4tn-F033sikwsuY9TslOZe5PfrSl41X5yLTXP9k2kqr79jPi9y1ZZfQ3-Qf3FjcZaeOc4fDeWGoHk
references:
- https://www.ddpoc.com/DVB-2021-2484.html
---

# 海康威视 远程视频监控管理系统 /config.ini 数据库信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bFiHCBqx1_z-I-fpUsHL-5Y5PUXTjnrq2mvkneaIMUC-kPMxAZsmorAUkWnAGj62xki2IN4tn-F033sikwsuY9TslOZe5PfrSl41X5yLTXP9k2kqr79jPi9y1ZZfQ3-Qf3FjcZaeOc4fDeWGoHk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：海康威视
- **收录日期**：2021-05-26
- **PoC 状态**：Not yet public

## 描述

杭州海康威视数字技术股份有限公司 远程视频监控管理系统 访问/config.ini 可看到数据库敏感信息,访问/test.php 可看到phpinfo()信息.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2484.html

---
title: DSMall 移动商城网店系统 cart参数 反序列化代码执行漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: DSMall
published: '2024-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IfqgL9OeacDtAOh6g-0-iBUAn3S2JMXfORRL8EgFSOI1cddM5O3mHa0OcTeeRsBmKmLOiVrCVmZrz2J7TIsv0dOglvHPQrTkpDpP4JzCTyl_Da8zLc0kF2vs_UpQHy6zE1pxXw
references:
- https://rivers.chaitin.cn/blog/cq94qv10lnechd2442p0
- https://www.anquanke.com/post/id/203461
- https://gt4404gb.com/archives/1197
- https://avd.aliyun.com/detail?id=AVD-2021-902976
- https://www.ddpoc.com/DVB-2023-5657.html
- https://ddpoc.com/DVB-2025-8729.html
---

# DSMall 移动商城网店系统 cart参数 反序列化代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IfqgL9OeacDtAOh6g-0-iBUAn3S2JMXfORRL8EgFSOI1cddM5O3mHa0OcTeeRsBmKmLOiVrCVmZrz2J7TIsv0dOglvHPQrTkpDpP4JzCTyl_Da8zLc0kF2vs_UpQHy6zE1pxXw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：DSMall
- **收录日期**：2024-07-03
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://rivers.chaitin.cn/blog/cq94qv10lnechd2442p0
- https://www.anquanke.com/post/id/203461
- https://gt4404gb.com/archives/1197
- https://avd.aliyun.com/detail?id=AVD-2021-902976
- https://www.ddpoc.com/DVB-2023-5657.html
- https://ddpoc.com/DVB-2025-8729.html

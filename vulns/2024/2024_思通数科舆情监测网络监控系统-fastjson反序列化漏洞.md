---
title: 思通数科舆情监测网络监控系统 fastjson反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: 思通数科舆情监测网络监控系统
published: '2024-10-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9txSm6zVPt7hpBjaQkkt8Fmqn0UjgOqehCNgYA2jIS9P0KNy0TuA18V0SQ3YrFKuKXMxSfs2GaPYPci3ZYFrNJj1GgRsSMl5kD4Ioz575ox4EEnoOSXsHWZlGql5XcKA
references:
- https://www.secevery.com/toBugInfo?id=1822886788491026434
- https://gitee.com/fzm-g/yuqing
- https://github.com/javabloger/yuqing
- https://github.com/stonedtman/yuqing-manager
- https://gitee.com/stonedtx/yuqing
- https://90apt.com/4972
- http://highgerms.github.io/2024/03/03/%E8%88%86%E6%83%85%E5%88%86%E6%9E%90%E7%B3%BB%E7%BB%9F%E5%88%9D%E6%8E%A2/
- https://www.gitlink.org.cn/dnrops/wy876_POC
- https://github.com/W01fh4cker/LearnFastjsonVulnFromZero-Basic
---

# 思通数科舆情监测网络监控系统 fastjson反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9txSm6zVPt7hpBjaQkkt8Fmqn0UjgOqehCNgYA2jIS9P0KNy0TuA18V0SQ3YrFKuKXMxSfs2GaPYPci3ZYFrNJj1GgRsSMl5kD4Ioz575ox4EEnoOSXsHWZlGql5XcKA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：思通数科舆情监测网络监控系统
- **收录日期**：2024-10-17
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1822886788491026434
- https://gitee.com/fzm-g/yuqing
- https://github.com/javabloger/yuqing
- https://github.com/stonedtman/yuqing-manager
- https://gitee.com/stonedtx/yuqing
- https://90apt.com/4972
- http://highgerms.github.io/2024/03/03/%E8%88%86%E6%83%85%E5%88%86%E6%9E%90%E7%B3%BB%E7%BB%9F%E5%88%9D%E6%8E%A2/
- https://www.gitlink.org.cn/dnrops/wy876_POC
- https://github.com/W01fh4cker/LearnFastjsonVulnFromZero-Basic

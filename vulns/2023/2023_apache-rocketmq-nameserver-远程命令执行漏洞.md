---
title: Apache RocketMQ NameServer 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: apache
product: Apache RocketMQ NameServer
published: '2023-07-13 10:05:27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KFwrlNUYZx6f61Czn6cRkkuQmNsQYqQuPEv42FU2wFPZRtFN23aMRUwLjUBhoAVskWM78Y28vBeZQOeoyZ23P9_QAbpFHINzJQ8g4qAd
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-RocketMQ-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-37582.md
- https://zhuanlan.zhihu.com/p/646614752
- https://stack.chaitin.com/techblog/detail/126
- https://www.cnblogs.com/spmonkey/p/17767846.html
- https://cloud.tencent.com/developer/article/2470144
- https://avd.aliyun.com/detail?id=AVD-2023-37582
- https://www.h3c.com/cn/d_202309/1928942_30003_0.htm
- https://zhuanlan.zhihu.com/p/644714481
- https://www.secrss.com/articles/56677
- https://nvd.nist.gov/vuln/detail/CVE-2023-37582
- https://github.com/apache/rocketmq/pull/6843
---

# Apache RocketMQ NameServer 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KFwrlNUYZx6f61Czn6cRkkuQmNsQYqQuPEv42FU2wFPZRtFN23aMRUwLjUBhoAVskWM78Y28vBeZQOeoyZ23P9_QAbpFHINzJQ8g4qAd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Apache RocketMQ NameServer
- **收录日期**：2023-07-13 10:05:27
- **PoC 状态**：Not yet public

## 描述

Apache RocketMQ是美国阿帕奇（Apache）基金会的一款轻量级的数据处理平台和消息传递引擎。 Apache RocketMQ 存在代码注入漏洞，该漏洞源于当NameServer地址在外网泄露且缺乏权限验证时，NameServer组件仍然存在远程命令执行漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-RocketMQ-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-37582.md
- https://zhuanlan.zhihu.com/p/646614752
- https://stack.chaitin.com/techblog/detail/126
- https://www.cnblogs.com/spmonkey/p/17767846.html
- https://cloud.tencent.com/developer/article/2470144
- https://avd.aliyun.com/detail?id=AVD-2023-37582
- https://www.h3c.com/cn/d_202309/1928942_30003_0.htm
- https://zhuanlan.zhihu.com/p/644714481
- https://www.secrss.com/articles/56677
- https://nvd.nist.gov/vuln/detail/CVE-2023-37582
- https://github.com/apache/rocketmq/pull/6843

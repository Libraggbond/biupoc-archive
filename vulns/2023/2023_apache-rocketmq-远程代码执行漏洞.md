---
title: Apache RocketMQ 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: apache
product: Apache RocketMQ
published: '2023-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5xB6Pt8wNDM53q0SWLn-fkqHtYrP2JRknNz9J2gFROvfLN4swRNNV15TZuORftRrzY29CQbkGOugE5lVbph5xMeo5Q
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-RocketMQ-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-37582.md
- https://www.cnblogs.com/hetianlab/p/17598921.html
- https://avd.aliyun.com/detail?id=AVD-2023-33246
- https://stack.chaitin.com/techblog/detail/126
- https://github.com/Le1a/CVE-2023-33246
- https://zhuanlan.zhihu.com/p/644714481
- https://comate.baidu.com/zh/page/ummgro36mvo
- https://www.h3c.com/cn/d_202309/1928941_30003_0.htm
- https://www.cnblogs.com/spmonkey/p/17767846.html
- https://cloud.tencent.com/developer/article/2316146
- https://nvd.nist.gov/vuln/detail/CVE-2023-33246
- https://github.com/jakabakos/CVE-2023-33246_Apache_RocketMQ_RCE
- https://www.rapid7.com/db/vulnerabilities/apache-rocketmq-cve-2023-33246/
- https://www.fortiguard.com/outbreak-alert/apache-rocketmq-rce
---

# Apache RocketMQ 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5xB6Pt8wNDM53q0SWLn-fkqHtYrP2JRknNz9J2gFROvfLN4swRNNV15TZuORftRrzY29CQbkGOugE5lVbph5xMeo5Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Apache RocketMQ
- **收录日期**：2023-07-11
- **PoC 状态**：Not yet public

## 描述

RocketMQ 5.1.0及以下版本，在一定条件下，存在远程命令执行风险。RocketMQ的NameServer、Broker、Controller等多个组件外网泄露，缺乏权限验证，攻击者可以利用该漏洞利用更新配置功能以RocketMQ运行的系统用户身份执行命令。 此外，攻击者可以通过伪造 RocketMQ 协议内容来达到同样的效果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-RocketMQ-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-37582.md
- https://www.cnblogs.com/hetianlab/p/17598921.html
- https://avd.aliyun.com/detail?id=AVD-2023-33246
- https://stack.chaitin.com/techblog/detail/126
- https://github.com/Le1a/CVE-2023-33246
- https://zhuanlan.zhihu.com/p/644714481
- https://comate.baidu.com/zh/page/ummgro36mvo
- https://www.h3c.com/cn/d_202309/1928941_30003_0.htm
- https://www.cnblogs.com/spmonkey/p/17767846.html
- https://cloud.tencent.com/developer/article/2316146
- https://nvd.nist.gov/vuln/detail/CVE-2023-33246
- https://github.com/jakabakos/CVE-2023-33246_Apache_RocketMQ_RCE
- https://www.rapid7.com/db/vulnerabilities/apache-rocketmq-cve-2023-33246/
- https://www.fortiguard.com/outbreak-alert/apache-rocketmq-rce

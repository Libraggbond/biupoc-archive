---
title: kibana 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: elastic
product: Kibana
published: '2021-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/R67Zutjr3iZLOQpAhsreqBQwuvB3cpWFi5llyNlINI5x5A2Okn7tGGhv6iZZ1ihMlkwEls7lKQ
references:
- https://www.gm7.org/archives/24339
- https://blog.csdn.net/2301_76631050/article/details/140938669
- https://vlambda.com/wz_7ivkF4HbOPm.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Kibana/%EF%BC%88CVE-2019-7609%EF%BC%89Kibana%20%3C%206.6.0%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C/
- https://nic.yznu.edu.cn/2022/0820/c1355a209290/page.htm
- https://www.cnblogs.com/bingtang123/p/14708827.html
- https://zhuanlan.zhihu.com/p/61215662
- https://github.com/jas502n/kibana-RCE
- https://www.ddpoc.com/poc/DVB-2021-348.html
- https://nvd.nist.gov/vuln/detail/cve-2019-7609
---

# kibana 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/R67Zutjr3iZLOQpAhsreqBQwuvB3cpWFi5llyNlINI5x5A2Okn7tGGhv6iZZ1ihMlkwEls7lKQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Kibana
- **收录日期**：2021-03-11
- **PoC 状态**：Not yet public

## 描述

Kibana是一个开源的数据分析和可视化平台，旨在与Elasticsearch协同工作，帮助分析师通过图形的方式来理解复杂的数据流动。Kibana拥有一个基于浏览器的管理界面，可实时从Elasticsearch中获取数据，然后执行高级数据分析，最后将结果以图表，表格和地图的形式呈现出来。在默认设置下，Kibana会开放在端口5601上，但某些开发人员可能会更改端口。Kibana本身没有任何安全性设置，例如session管理等。尽管管理员可以手动配置第三方插件（如Search Guard）来启用身份验证，但这就显得比较繁琐。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/24339
- https://blog.csdn.net/2301_76631050/article/details/140938669
- https://vlambda.com/wz_7ivkF4HbOPm.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Kibana/%EF%BC%88CVE-2019-7609%EF%BC%89Kibana%20%3C%206.6.0%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C/
- https://nic.yznu.edu.cn/2022/0820/c1355a209290/page.htm
- https://www.cnblogs.com/bingtang123/p/14708827.html
- https://zhuanlan.zhihu.com/p/61215662
- https://github.com/jas502n/kibana-RCE
- https://www.ddpoc.com/poc/DVB-2021-348.html
- https://nvd.nist.gov/vuln/detail/cve-2019-7609

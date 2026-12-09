---
title: kubernetes-metrics信息泄露漏洞
cve: ''
severity: 低危
type: 信息泄漏
vendor: ''
product: kubernetes-metrics
published: '2026-06-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TSqTFh2J_kIbRAHN3JXNdXFEDv24b9p4Hp1RwEaw_6o4KO7NP_AHVmXpoKgLNC191GSyMjBJAliuhuQN0ZKL
references:
- https://avd.aliyun.com/detail?id=AVD-2019-10223
- http://zone.ci/vulns/ys/316711.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-64317
- https://ddpoc.com/DVB-2026-11271.html
- https://cloud.tencent.com/developer/article/2494698
- https://www.htstack.com/news/124575.shtml
- https://zone.huoxian.cn/d/1333-kubecon-prometheus-kubernetes
- https://cloud.tencent.com/developer/article/2513320
- https://kb.transwarp.cn/posts/13346
- https://www.sysdig.com/blog/exposed-prometheus-exploit-kubernetes-kubeconeu
---

# kubernetes-metrics信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TSqTFh2J_kIbRAHN3JXNdXFEDv24b9p4Hp1RwEaw_6o4KO7NP_AHVmXpoKgLNC191GSyMjBJAliuhuQN0ZKL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：kubernetes-metrics
- **收录日期**：2026-06-01
- **PoC 状态**：Not yet public

## 描述

kube-state-metrics 1.7.0版本和1.7.1版本中存在安全漏洞。攻击者可利用该漏洞泄露敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2019-10223
- http://zone.ci/vulns/ys/316711.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-64317
- https://ddpoc.com/DVB-2026-11271.html
- https://cloud.tencent.com/developer/article/2494698
- https://www.htstack.com/news/124575.shtml
- https://zone.huoxian.cn/d/1333-kubecon-prometheus-kubernetes
- https://cloud.tencent.com/developer/article/2513320
- https://kb.transwarp.cn/posts/13346
- https://www.sysdig.com/blog/exposed-prometheus-exploit-kubernetes-kubeconeu

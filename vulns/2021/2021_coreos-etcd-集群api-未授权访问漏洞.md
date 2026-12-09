---
title: CoreOS etcd 集群API-未授权访问漏洞
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: etcd
product: etcd
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yqagyLEdPwN9hq6bG4PdSzIumu2Vq0X21s4zW6H1Nub6HFthbXr70_KZy20LwmCS9ze0ajFdbmlXq8GXW6WnDGQi5hMSRg
references:
- https://www.ddpoc.com/DVB-2021-156.html
---

# CoreOS etcd 集群API-未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yqagyLEdPwN9hq6bG4PdSzIumu2Vq0X21s4zW6H1Nub6HFthbXr70_KZy20LwmCS9ze0ajFdbmlXq8GXW6WnDGQi5hMSRg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：etcd
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】CoreOS ETCD 【漏洞描述】ETCD是CoreOS公司发起的一个开源项目，ETCD是用于共享配置和服务发现的分布式，一致性的KV存储系统。CoreOS etcd集群API存在未授权访问漏洞，泄露地址是etcd 用作所有群集数据的Kubernetes后备存储区，该区存在大量的密钥、敏感信息、密码等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-156.html

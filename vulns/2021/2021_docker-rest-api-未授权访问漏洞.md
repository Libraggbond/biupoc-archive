---
title: Docker REST API 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: docker
published: '2021-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/adUAWQJhoV2R1hETRl752NhrBK9zeSKfTByspX_aVeg4D5Wf5FYya1B7rttOND8vy0Wot1N3xf9wllXh6QX_oA
references:
- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.zh-cn.md
- https://cloud.tencent.com/developer/article/2321247
- https://www.cnblogs.com/zpchcbd/p/17826505.html
- https://wiki.teamssix.com/cloudnative/docker/docker-remote-api-unauth-escape
- https://zhuanlan.zhihu.com/p/142798377
- https://askding.github.io/Kali/Exploit/Docker.html
- https://cn-sec.com/archives/3010886.html
- https://juejin.cn/post/7022625487398633502
- https://zone.huoxian.cn/d/1165-docker-api-2375
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Docker/Docker%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE/
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cloud/Docker-daemon-api-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E-RCE.md
- https://developer.aliyun.com/article/1326520
- https://cloud.tencent.com/developer/article/2148882
- https://tttang.com/archive/357/
- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.md
---

# Docker REST API 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/adUAWQJhoV2R1hETRl752NhrBK9zeSKfTByspX_aVeg4D5Wf5FYya1B7rttOND8vy0Wot1N3xf9wllXh6QX_oA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：docker
- **收录日期**：2021-03-11
- **PoC 状态**：Not yet public

## 描述

该未授权访问漏洞是因为docker remote api可以执行docker命令，从官方文档可以看出，该接口是目的是取代docker 命令界面，通过url操作docker。Docker remote Api未授权访问的攻击原理是通过向运行该应用的服务器写文件，从而拿到服务器的权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.zh-cn.md
- https://cloud.tencent.com/developer/article/2321247
- https://www.cnblogs.com/zpchcbd/p/17826505.html
- https://wiki.teamssix.com/cloudnative/docker/docker-remote-api-unauth-escape
- https://zhuanlan.zhihu.com/p/142798377
- https://askding.github.io/Kali/Exploit/Docker.html
- https://cn-sec.com/archives/3010886.html
- https://juejin.cn/post/7022625487398633502
- https://zone.huoxian.cn/d/1165-docker-api-2375
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Docker/Docker%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE/
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cloud/Docker-daemon-api-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E-RCE.md
- https://developer.aliyun.com/article/1326520
- https://cloud.tencent.com/developer/article/2148882
- https://tttang.com/archive/357/
- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.md

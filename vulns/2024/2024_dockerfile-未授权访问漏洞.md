---
title: Dockerfile 未授权访问漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: docker
published: '2024-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5A4HYJs19PZR9-qjlaTMCX3oSRSgudeWf2Y19Q2hbq5EFOJaGG2QJm5udQgzR87mr5du6Y9hidSAnfI
references:
- https://cloud.tencent.com/developer/article/2169106
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cloud/Docker-daemon-api-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E-RCE.md
- https://www.cnblogs.com/cute-puli/p/17127226.html
- https://zhuanlan.zhihu.com/p/645977020
- https://zone.huoxian.cn/d/1165-docker-api-2375
- https://blog.csdn.net/weixin_67503304/article/details/126371771
- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.zh-cn.md
- https://tttang.com/archive/357/
- https://developer.aliyun.com/article/1220984
- https://juejin.cn/post/7022625487398633502
- https://askding.github.io/Kali/Exploit/Docker.html
- https://wiki.teamssix.com/cloudnative/docker/docker-remote-api-unauth-escape
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Docker/Docker%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE/
- https://www.modb.pro/db/152994
- https://blog.nsfocus.net/docker-remote-api-unauthorized-access-vulnerability/
- https://cloud.tencent.com/developer/article/1856612
- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.md
---

# Dockerfile 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5A4HYJs19PZR9-qjlaTMCX3oSRSgudeWf2Y19Q2hbq5EFOJaGG2QJm5udQgzR87mr5du6Y9hidSAnfI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：docker
- **收录日期**：2024-12-19
- **PoC 状态**：Not yet public

## 描述

未授权访问漏洞是指攻击者未经过身份验证或绕过身份验证机制，就能够访问系统资源或执行敏感操作的安全漏洞。这种漏洞可能导致敏感信息泄露、数据篡改、服务中断等严重后果，给系统安全性带来极大威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cloud.tencent.com/developer/article/2169106
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cloud/Docker-daemon-api-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E-RCE.md
- https://www.cnblogs.com/cute-puli/p/17127226.html
- https://zhuanlan.zhihu.com/p/645977020
- https://zone.huoxian.cn/d/1165-docker-api-2375
- https://blog.csdn.net/weixin_67503304/article/details/126371771
- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.zh-cn.md
- https://tttang.com/archive/357/
- https://developer.aliyun.com/article/1220984
- https://juejin.cn/post/7022625487398633502
- https://askding.github.io/Kali/Exploit/Docker.html
- https://wiki.teamssix.com/cloudnative/docker/docker-remote-api-unauth-escape
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Docker/Docker%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE/
- https://www.modb.pro/db/152994
- https://blog.nsfocus.net/docker-remote-api-unauthorized-access-vulnerability/
- https://cloud.tencent.com/developer/article/1856612
- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.md

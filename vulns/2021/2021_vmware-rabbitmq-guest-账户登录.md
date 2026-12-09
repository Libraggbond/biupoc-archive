---
title: VMware RabbitMQ Guest 账户登录
cve: ''
severity: 高危
type: 不安全的配置
vendor: vmware
product: RabbitMQ
published: '2021-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ld2ZX65bSHmLeolyNceArCYOR7JbSmhnKybulYCRE430nHDy4Kn-LZSmsaOq6cdRb9281lHKj9rpqks
references:
- https://www.cnblogs.com/FengGeBlog/p/13905541.html
- https://rabbitmq.cn/docs/access-control
- https://www.cnblogs.com/vurtne-lu/p/7573972.html
- https://segmentfault.com/a/1190000023366224
- https://rabbitmq.cn/docs/configure
- https://www.cnblogs.com/tjudzj/p/9223748.html
- https://www.cnblogs.com/yyee/p/14291300.html
- https://knowledge.broadcom.com/external/article/410212/vmware-cloud-director-fails-to-connect-t.html
- https://www.rabbitmq.com/docs/access-control
- https://stackoverflow.com/questions/27870508/can-rabbitmq-2-1-0-allow-guest-user-remotely
- https://github.com/bitnami/containers/issues/53114
- https://www.cnblogs.com/netonline/p/7678321.html
---

# VMware RabbitMQ Guest 账户登录

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ld2ZX65bSHmLeolyNceArCYOR7JbSmhnKybulYCRE430nHDy4Kn-LZSmsaOq6cdRb9281lHKj9rpqks) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：不安全的配置
- **影响产品**：RabbitMQ
- **收录日期**：2021-07-07
- **PoC 状态**：Not yet public

## 描述

RabbitMQ 存在默认账户guest/guest登录漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/FengGeBlog/p/13905541.html
- https://rabbitmq.cn/docs/access-control
- https://www.cnblogs.com/vurtne-lu/p/7573972.html
- https://segmentfault.com/a/1190000023366224
- https://rabbitmq.cn/docs/configure
- https://www.cnblogs.com/tjudzj/p/9223748.html
- https://www.cnblogs.com/yyee/p/14291300.html
- https://knowledge.broadcom.com/external/article/410212/vmware-cloud-director-fails-to-connect-t.html
- https://www.rabbitmq.com/docs/access-control
- https://stackoverflow.com/questions/27870508/can-rabbitmq-2-1-0-allow-guest-user-remotely
- https://github.com/bitnami/containers/issues/53114
- https://www.cnblogs.com/netonline/p/7678321.html

---
title: SpringBoot Actuator shutdown 端点未授权访问
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: SpringBoot Actuator
published: '2023-11-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oAkt86wSE871m5yGJZOw6bex8oDSVSFrZm4mySvrNI7asWJ0Mo1riiUFyHXoRhniBiH3JACbLSqoEiQjVUFcbj_YKvSJ43kodEMkNa8
references:
- https://zhuanlan.zhihu.com/p/602691208
- https://blog.csdn.net/weixin_44106034/article/details/133934404
- https://apifox.com/apiskills/how-to-use-spring-boot-actuator-2/
- https://github.com/rabbitmask/SB-Actuator
- https://www.wangsu.com/news/content/blog/3741
- https://comate.baidu.com/zh/page/ilk8i1rh6ca
- https://www.nowcoder.com/discuss/396603397997162496
- https://www.cnblogs.com/vipsoft/p/17859847.html
- https://rivers.chaitin.cn/blog/cq940510lnechd242kvg
- https://zhuanlan.zhihu.com/p/407710777
- https://www.yisu.com/zixun/729033.html
- https://blog.csdn.net/Arvin627/article/details/147621176
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/spring-boot-misconfiguration-spring-boot-actuator-shutdown-endpoint-is-web-exposed
- https://www.herodevs.com/blog-posts/cve-2026-40976-spring-boot-4-0-actuator-authorization-bypass
- https://www.acunetix.com/vulnerabilities/web/spring-boot-misconfiguration-spring-boot-actuator-shutdown-endpoint-is-web-exposed/
- https://r0yanx.com/2020/06/05/Spring-Boot-Actuators%E6%9C%AA%E6%8E%88%E6%9D%83GetShell/
---

# SpringBoot Actuator shutdown 端点未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oAkt86wSE871m5yGJZOw6bex8oDSVSFrZm4mySvrNI7asWJ0Mo1riiUFyHXoRhniBiH3JACbLSqoEiQjVUFcbj_YKvSJ43kodEMkNa8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：SpringBoot Actuator
- **收录日期**：2023-11-27
- **PoC 状态**：Not yet public

## 描述

SpringBoot Actuator shutdown 端点未授权访问，通过shutdown 端口可以将应用关闭。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/602691208
- https://blog.csdn.net/weixin_44106034/article/details/133934404
- https://apifox.com/apiskills/how-to-use-spring-boot-actuator-2/
- https://github.com/rabbitmask/SB-Actuator
- https://www.wangsu.com/news/content/blog/3741
- https://comate.baidu.com/zh/page/ilk8i1rh6ca
- https://www.nowcoder.com/discuss/396603397997162496
- https://www.cnblogs.com/vipsoft/p/17859847.html
- https://rivers.chaitin.cn/blog/cq940510lnechd242kvg
- https://zhuanlan.zhihu.com/p/407710777
- https://www.yisu.com/zixun/729033.html
- https://blog.csdn.net/Arvin627/article/details/147621176
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/spring-boot-misconfiguration-spring-boot-actuator-shutdown-endpoint-is-web-exposed
- https://www.herodevs.com/blog-posts/cve-2026-40976-spring-boot-4-0-actuator-authorization-bypass
- https://www.acunetix.com/vulnerabilities/web/spring-boot-misconfiguration-spring-boot-actuator-shutdown-endpoint-is-web-exposed/
- https://r0yanx.com/2020/06/05/Spring-Boot-Actuators%E6%9C%AA%E6%8E%88%E6%9D%83GetShell/

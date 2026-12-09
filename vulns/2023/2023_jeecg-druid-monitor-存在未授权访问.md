---
title: Jeecg Druid Monitor 存在未授权访问
cve: ''
severity: 高危
type: 未授权访问
vendor: apache
product: Jeecg
published: '2023-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dcEVKRaZtbl4lRAGLOm4cdbc31GjjbSfYKYh3k4BtqZfGKUXyomMryIxLsBwRRwAyHvLz9A7eG8JGdTen2u7BUlGvKo
references:
- https://ddpoc.com/DVB-2024-7674.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Druid/Druid%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E/
- https://comate.baidu.com/zh/page/03ilavemaj7
- https://blog.takake.com/posts/16557/
- https://www.cnblogs.com/cwkiller/p/12483223.html
- https://zhuanlan.zhihu.com/p/673523895
- https://szczecin.github.io/2023/10/06/Druid-Session/
- https://avd.aliyun.com/detail?id=AVD-2021-883349
- https://www.wanganke.com/web/article/show/2942
---

# Jeecg Druid Monitor 存在未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dcEVKRaZtbl4lRAGLOm4cdbc31GjjbSfYKYh3k4BtqZfGKUXyomMryIxLsBwRRwAyHvLz9A7eG8JGdTen2u7BUlGvKo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Jeecg
- **收录日期**：2023-03-13
- **PoC 状态**：Not yet public

## 描述

JEECG是北京国炬信息技术有限公司开发一款基于代码生成器的快速开发平台，集成完善的工作流平台，独创开发模式(Online Coding模式->代码生成器模式->手工MERGE智能开发) 可以帮助解决Java项目60%的重复工作，让开发更多关注业务逻辑，该平台集成了druid组件（阿里巴巴开源平台上一个数据库连接池实现），但在老版本中 JEECG未对该组件设置访问控制，造成了未授权访问漏洞 攻击者可以查看druid中的各种监控数据,其中包括服务器所有与的session，攻击者若获取到后台用户session，可登录后台，结合其他漏洞获取webshell。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2024-7674.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Druid/Druid%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E/
- https://comate.baidu.com/zh/page/03ilavemaj7
- https://blog.takake.com/posts/16557/
- https://www.cnblogs.com/cwkiller/p/12483223.html
- https://zhuanlan.zhihu.com/p/673523895
- https://szczecin.github.io/2023/10/06/Druid-Session/
- https://avd.aliyun.com/detail?id=AVD-2021-883349
- https://www.wanganke.com/web/article/show/2942

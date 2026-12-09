---
title: PowerJob appId参数 敏感信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: powerjob
product: PowerJob
published: '2023-09-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fJCznJo21CORs-ZX7KIZ1VR2d2Y57ul0MC2cmdukx1wZvt8Q9E3W7HBwIJViLHuJ1j_LhvzqPmFPaFVDyQZZckrrU_773kc8
references:
- https://stack.chaitin.com/vuldb/detail/8f8f1a6b-401b-46b7-a9b1-83844923770a
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/PowerJob-list-%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E-CVE-2023-29923.md
- https://zhuanlan.zhihu.com/p/651289122
- https://zhi.oscs1024.com/4854.html
- https://juejin.cn/post/7269804078690304055
- https://avd.aliyun.com/detail?id=AVD-2023-36106
- https://www.ddpoc.com/DVB-2023-4254.html
- https://stack.chaitin.com/poc/detail/3208
- https://cloud.baidu.com/article/3257457
- https://avd.aliyun.com/detail?id=AVD-2023-29923
---

# PowerJob appId参数 敏感信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fJCznJo21CORs-ZX7KIZ1VR2d2Y57ul0MC2cmdukx1wZvt8Q9E3W7HBwIJViLHuJ1j_LhvzqPmFPaFVDyQZZckrrU_773kc8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：PowerJob
- **收录日期**：2023-09-11
- **PoC 状态**：Not yet public

## 描述

PowerJob是一个开源分布式计算和作业调度框架，它允许开发人员在自己的应用程序中轻松调度任务。 powerjob 4.3.2 版本及之前版本存在安全漏洞，该漏洞源于存在一个错误的访问控制漏洞，通过对appId参数进行查询，可以获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/8f8f1a6b-401b-46b7-a9b1-83844923770a
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/PowerJob-list-%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E-CVE-2023-29923.md
- https://zhuanlan.zhihu.com/p/651289122
- https://zhi.oscs1024.com/4854.html
- https://juejin.cn/post/7269804078690304055
- https://avd.aliyun.com/detail?id=AVD-2023-36106
- https://www.ddpoc.com/DVB-2023-4254.html
- https://stack.chaitin.com/poc/detail/3208
- https://cloud.baidu.com/article/3257457
- https://avd.aliyun.com/detail?id=AVD-2023-29923

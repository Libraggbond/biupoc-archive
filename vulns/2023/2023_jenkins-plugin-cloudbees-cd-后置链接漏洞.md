---
title: Jenkins Plugin CloudBees CD 后置链接漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: jenkins
product: Jenkins
published: '2023-10-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5YIRxpalG6LIG-1cyO5UlpK8ThzH5XbTTXF17CGcldgCARK5doVw5Fbdr9rLviYoaHQiYioGPjoi5k482v46WHMQSy3uNZ-D3g
references:
- https://stack.chaitin.com/vuldb/detail/862c21ed-b34e-4f6b-b1dd-bd1762f591bb
---

# Jenkins Plugin CloudBees CD 后置链接漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5YIRxpalG6LIG-1cyO5UlpK8ThzH5XbTTXF17CGcldgCARK5doVw5Fbdr9rLviYoaHQiYioGPjoi5k482v46WHMQSy3uNZ-D3g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Jenkins
- **收录日期**：2023-10-26
- **PoC 状态**：Not yet public

## 描述

Jenkins和Jenkins Plugin都是Jenkins开源的产品。Jenkins是一个应用软件。一个开源自动化服务器Jenkins提供了数百个插件来支持构建，部署和自动化任何项目。Jenkins Plugin是一个应用软件。 Jenkins Plugin CloudBees CD 1.1.32版本及之前版本存在安全漏洞。攻击者利用该漏洞能够配置作业以删除 Jenkins 上的任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/862c21ed-b34e-4f6b-b1dd-bd1762f591bb

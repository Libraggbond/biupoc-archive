---
title: 浪潮政务审批平台 /PolicyList.aspx 路径存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 浪潮
product: 浪潮政务审批平台
published: '2023-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c77wPTraR4bG6nW8MXe6AULwmP1FrZHA9hBCVqz4MVRUnRqkfaYKkjAVJ7qy4AF1EYV0XSVUf4-nXaxxoz63KgRqAGuFIA8QEPdLjcJ1yz9pdbLO1KPPOAD30VMMnKEO
references:
- https://stack.chaitin.com/vuldb/detail/8d06f0f0-8ec2-4282-80bd-8bdf507b7a3b
---

# 浪潮政务审批平台 /PolicyList.aspx 路径存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c77wPTraR4bG6nW8MXe6AULwmP1FrZHA9hBCVqz4MVRUnRqkfaYKkjAVJ7qy4AF1EYV0XSVUf4-nXaxxoz63KgRqAGuFIA8QEPdLjcJ1yz9pdbLO1KPPOAD30VMMnKEO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：浪潮政务审批平台
- **收录日期**：2023-03-13
- **PoC 状态**：Not yet public

## 描述

浪潮政务系统PolicyList.aspx文件infoflowId参数sql注入，黑客可以直接执行SQL语句，从而控制整个服务器：获取数据、修改数据、删除数据等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/8d06f0f0-8ec2-4282-80bd-8bdf507b7a3b

---
title: Kubeflow Dashboard /api/workgroup/env-info 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Kubeflow Dashboard
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FPJ8pTlUaleSWxOA7qwROWv69HRITL4sIOhs_HrBvUJClJ5qaAhfoW3PgAJ5ckksND2ccqXhtrplRATii-qirIYEIl-1bzsFSBuQ1N8gdl6TI5g9I7uXVDQw3A
references:
- https://github.com/kubeflow/kubeflow/issues/4788
- https://www.aliyun.com/notice/116427
- https://cloud.tencent.com/announce/detail/1142
- https://www.huaweicloud.com/notice/2018/20200614233532548.html
- https://www.huaweicloud.com/intl/en-us/notice/20200615174651534.html
- https://insinuator.net/2026/05/cve-2026-47237-overly-permissive-istio-permissions-allow-kubeflow-authorization-token-stealing/
---

# Kubeflow Dashboard /api/workgroup/env-info 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FPJ8pTlUaleSWxOA7qwROWv69HRITL4sIOhs_HrBvUJClJ5qaAhfoW3PgAJ5ckksND2ccqXhtrplRATii-qirIYEIl-1bzsFSBuQ1N8gdl6TI5g9I7uXVDQw3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Kubeflow Dashboard
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

Kubeflow是Google推出的开源机器学习工具包，旨在让Kubernetes上的机器学习工作流变得简单、可移植和可扩展。Kubeflow Central Dashboard是Kubeflow的核心管理界面，用于管理和监控机器学习工作流、实验和模型训练任务。Kubeflow Dashboard /api/workgroup/env-info 接口存在未授权访问漏洞，攻击者无需认证即可访问该接口获取系统环境信息和配置数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kubeflow/kubeflow/issues/4788
- https://www.aliyun.com/notice/116427
- https://cloud.tencent.com/announce/detail/1142
- https://www.huaweicloud.com/notice/2018/20200614233532548.html
- https://www.huaweicloud.com/intl/en-us/notice/20200615174651534.html
- https://insinuator.net/2026/05/cve-2026-47237-overly-permissive-istio-permissions-allow-kubeflow-authorization-token-stealing/

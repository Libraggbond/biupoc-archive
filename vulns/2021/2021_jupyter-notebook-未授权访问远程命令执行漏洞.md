---
title: Jupyter Notebook 未授权访问远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: jupyter
product: Jupyter Notebook
published: '2021-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8f5C3q2OVIvUqJGsqnKCej9ZFtiWa0Mci4cIlikX9kF2RyRP9Utww9kURx3xBHKLOlRhT2SavYUn7YojtKGkFuyMWduAVmelZ1Q7HRyX8Bhm7ks
references:
- https://www.ddpoc.com/DVB-2021-2570.html
---

# Jupyter Notebook 未授权访问远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8f5C3q2OVIvUqJGsqnKCej9ZFtiWa0Mci4cIlikX9kF2RyRP9Utww9kURx3xBHKLOlRhT2SavYUn7YojtKGkFuyMWduAVmelZ1Q7HRyX8Bhm7ks) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Jupyter Notebook
- **收录日期**：2021-07-07
- **PoC 状态**：Not yet public

## 描述

Jupyter Notebook（此前被称为 IPython notebook）是一个交互式笔记本，支持运行 40 多种编程语言。如果管理员未为JupyterNotebook配置密码，将导致未授权访问漏洞，游客可在其中创建一个console并执行任意Python代码和命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2570.html

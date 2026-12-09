---
title: 速达软件 多款产品 /login/home_jsontest.action 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: 速达软件
published: '2025-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tjWCNbY7u_AMUUzCE5HhAj9A4QGXLcjv8cDQUmLIDK9UeoNpzs2jZagBfTr01pz9TnGAd097S5FXN4UWFByfKMODYq9uPF1vISQRND647z60l4rPM1BFt-cvRgzvF0VoXfhS
references:
- https://www.ddpoc.com/DVB-2023-4241.html
- https://cn-sec.com/archives/3814579.html
- https://www.ddpoc.com/DVB-2025-8774.html
- https://www.ddpoc.com/DVB-2025-8934.html
- https://cn-sec.com/archives/3984168.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%80%9F%E8%BE%BE%E8%BD%AF%E4%BB%B6/%E9%80%9F%E8%BE%BE%E8%BD%AF%E4%BB%B6%E5%85%A8%E7%B3%BB%E4%BA%A7%E5%93%81%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jjjj1029056414/article/details/134862083
---

# 速达软件 多款产品 /login/home_jsontest.action 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tjWCNbY7u_AMUUzCE5HhAj9A4QGXLcjv8cDQUmLIDK9UeoNpzs2jZagBfTr01pz9TnGAd097S5FXN4UWFByfKMODYq9uPF1vISQRND647z60l4rPM1BFt-cvRgzvF0VoXfhS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：速达软件
- **收录日期**：2025-02-28
- **PoC 状态**：Not yet public

## 描述

速达软件技术（广州）有限公司的多款产品存在命令执行漏洞。由于代码未对用户可控参数进行过滤，攻击者可以通过漏洞执行恶意构造的语句，从而执行任意命令或代码。这可能导致攻击者在服务器上执行任意命令、读写文件操作等，带来严重的安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4241.html
- https://cn-sec.com/archives/3814579.html
- https://www.ddpoc.com/DVB-2025-8774.html
- https://www.ddpoc.com/DVB-2025-8934.html
- https://cn-sec.com/archives/3984168.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%80%9F%E8%BE%BE%E8%BD%AF%E4%BB%B6/%E9%80%9F%E8%BE%BE%E8%BD%AF%E4%BB%B6%E5%85%A8%E7%B3%BB%E4%BA%A7%E5%93%81%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jjjj1029056414/article/details/134862083

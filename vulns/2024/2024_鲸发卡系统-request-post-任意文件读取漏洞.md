---
title: 鲸发卡系统 request_post 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 鲸发卡系统
published: '2024-07-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EMa88hI-rkvSnsJYPiWyn43rhmGTjZtCIhrqFwYzawL1ii3sY37SCILM6Ncy7JWLac7sh1NeZaTpnQ3ngDpUZi25aF6KsOxC7jPQ0N59Tro
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%8F%91%E5%8D%A1%E7%BD%91%E7%B3%BB%E7%BB%9F/%E9%B2%B8%E5%8F%91%E5%8D%A1%E7%B3%BB%E7%BB%9F%E8%87%AA%E5%8A%A8%E5%8F%91%E5%8D%A1%E7%BD%91request_post%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1813372578308464641
- https://blog.csdn.net/m0_46381222/article/details/143139703
- https://www.ddpoc.com/DVB-2024-7436.html
- https://cn-sec.com/archives/3140819.html
- https://cn-sec.com/archives/3042518.html
---

# 鲸发卡系统 request_post 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EMa88hI-rkvSnsJYPiWyn43rhmGTjZtCIhrqFwYzawL1ii3sY37SCILM6Ncy7JWLac7sh1NeZaTpnQ3ngDpUZi25aF6KsOxC7jPQ0N59Tro) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：鲸发卡系统
- **收录日期**：2024-07-09
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%8F%91%E5%8D%A1%E7%BD%91%E7%B3%BB%E7%BB%9F/%E9%B2%B8%E5%8F%91%E5%8D%A1%E7%B3%BB%E7%BB%9F%E8%87%AA%E5%8A%A8%E5%8F%91%E5%8D%A1%E7%BD%91request_post%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1813372578308464641
- https://blog.csdn.net/m0_46381222/article/details/143139703
- https://www.ddpoc.com/DVB-2024-7436.html
- https://cn-sec.com/archives/3140819.html
- https://cn-sec.com/archives/3042518.html

---
title: 东胜物流软件 /MsWlTruck/CertUpload 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 东胜
product: 东胜物流软件
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zc-a2F8XGh5IY4Qk_CpSSV3izr8wbuApyQ6MUC4AkecAerwGcf--hXbogn9UtHEGufm7Z2G1mh1o1wBaDyP8yi7fI7tPYBh5A0wP-gETcF4Z_Y9xM9U
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6CertUpload%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1858456344556519425
---

# 东胜物流软件 /MsWlTruck/CertUpload 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zc-a2F8XGh5IY4Qk_CpSSV3izr8wbuApyQ6MUC4AkecAerwGcf--hXbogn9UtHEGufm7Z2G1mh1o1wBaDyP8yi7fI7tPYBh5A0wP-gETcF4Z_Y9xM9U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：东胜物流软件
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

东胜物流软件是青岛东胜伟业软件有限公司一款集订单管理、仓库管理、运输管理等多种功能于一体的物流管理软件。该公司初创于2004年11月（前身为青岛景宏物流信息技术有限公司），专注于航运物流相关环节的产品和服务。东胜物流软件 /MsWlTruck/CertUpload 接口存在文件上传漏洞，未经身份验证的远程攻击者除了可以利用 文件上传漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6CertUpload%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1858456344556519425

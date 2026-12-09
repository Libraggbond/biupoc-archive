---
title: 英飞达影像存档与通讯系统 WebJobUpload 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: WebJobUpload
published: '2024-05-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PxQMltKS4743QV5V7ua-VBdk8Fllk2JSfaQoAa-TvuBDqEFO9OqnRJl6sivapS-1vgpUqaaK9aZ59UIQqa_AOl6Kk3goZ2X9hl43YHm-Ms-mNqHQ_aU3FoKZEKSMJ4625LuwbJo
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%8B%B1%E9%A3%9E%E8%BE%BE%E5%8C%BB%E5%AD%A6%E5%BD%B1%E5%83%8F%E5%AD%98%E6%A1%A3%E4%B8%8E%E9%80%9A%E4%BF%A1%E7%B3%BB%E7%BB%9F/%E8%8B%B1%E9%A3%9E%E8%BE%BE%E5%8C%BB%E5%AD%A6%E5%BD%B1%E5%83%8F%E5%AD%98%E6%A1%A3%E4%B8%8E%E9%80%9A%E4%BF%A1%E7%B3%BB%E7%BB%9FWebJobUpload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2750207.html
- https://www.ddpoc.com/DVB-2024-7255.html
- https://wenku.csdn.net/answer/1t3a4qs4ms
- https://www.secevery.com/toBugInfo?id=1810949011746758657
- https://cn-sec.com/archives/2779547.html
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
---

# 英飞达影像存档与通讯系统 WebJobUpload 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PxQMltKS4743QV5V7ua-VBdk8Fllk2JSfaQoAa-TvuBDqEFO9OqnRJl6sivapS-1vgpUqaaK9aZ59UIQqa_AOl6Kk3goZ2X9hl43YHm-Ms-mNqHQ_aU3FoKZEKSMJ4625LuwbJo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：WebJobUpload
- **收录日期**：2024-05-23
- **PoC 状态**：Not yet public

## 描述

英飞达影像存档与通讯(PACS)系统 WebJobUpload存在任意文件上传漏洞。文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%8B%B1%E9%A3%9E%E8%BE%BE%E5%8C%BB%E5%AD%A6%E5%BD%B1%E5%83%8F%E5%AD%98%E6%A1%A3%E4%B8%8E%E9%80%9A%E4%BF%A1%E7%B3%BB%E7%BB%9F/%E8%8B%B1%E9%A3%9E%E8%BE%BE%E5%8C%BB%E5%AD%A6%E5%BD%B1%E5%83%8F%E5%AD%98%E6%A1%A3%E4%B8%8E%E9%80%9A%E4%BF%A1%E7%B3%BB%E7%BB%9FWebJobUpload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2750207.html
- https://www.ddpoc.com/DVB-2024-7255.html
- https://wenku.csdn.net/answer/1t3a4qs4ms
- https://www.secevery.com/toBugInfo?id=1810949011746758657
- https://cn-sec.com/archives/2779547.html
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib

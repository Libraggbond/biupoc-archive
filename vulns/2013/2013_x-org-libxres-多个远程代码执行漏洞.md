---
title: X.Org libXRes 多个远程代码执行漏洞
cve: ''
severity: 中危
type: 整数溢出
vendor: ''
product: X.Org libXRes
published: '2013-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3Bg4lSQKLCV8OJpiMZ_Ryl1neS8yWhy5Y5HPKcW0gIxhoerGyr65MQQq44ofYs2oDcBgWzQ_A8TALXBR41YPq3K24bn_g2Y
references:
- https://zone.ci/aliyun/ali_nvd/202123.html
- https://www.tenablecloud.cn/plugins/nessus/79560
- https://zone.ci/aliyun/ali_nvd/202116.html
- https://www.tenablecloud.cn/plugins/nessus/79182
- https://www.tenablecloud.cn/plugins/nessus/78411
---

# X.Org libXRes 多个远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3Bg4lSQKLCV8OJpiMZ_Ryl1neS8yWhy5Y5HPKcW0gIxhoerGyr65MQQq44ofYs2oDcBgWzQ_A8TALXBR41YPq3K24bn_g2Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：整数溢出
- **影响产品**：X.Org libXRes
- **收录日期**：2013-06-16
- **PoC 状态**：Not yet public

## 描述

libXRes是X.Org软件基金会运作的一个X-Resource扩展专属的基于Xlib的客户端库。 X.org libXRes 1.0.6及更早版本中存在多个整数溢出漏洞。具有X servers权限的攻击者可通过与XResQueryClients和XResQueryClientResources函数有关的向量，利用该漏洞触发内存不足的分配和缓冲区溢出。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/202123.html
- https://www.tenablecloud.cn/plugins/nessus/79560
- https://zone.ci/aliyun/ali_nvd/202116.html
- https://www.tenablecloud.cn/plugins/nessus/79182
- https://www.tenablecloud.cn/plugins/nessus/78411

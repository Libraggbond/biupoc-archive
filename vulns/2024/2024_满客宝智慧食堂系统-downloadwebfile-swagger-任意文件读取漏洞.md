---
title: 满客宝智慧食堂系统 downloadWebFile.swagger 任意文件读取漏洞
cve: ''
severity: 中危
type: Dir-traversal
vendor: ''
product: 满客宝智慧食堂系统
published: '2024-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/X0A9nzFk1XUzS96kQ1w8JlVHksvcHI9c_TJlSQPnBF4ZGJJKV1JyfErjoylA-CeXtsGKlaPqvk002mdXqR95ogIBHR7aC-wDPFcGYanKKleC7R0XsjJKBV1G0ehYH6EGKIkIeHOLhw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%BB%A1%E5%AE%A2%E5%AE%9D%E6%99%BA%E6%85%A7%E9%A3%9F%E5%A0%82%E7%B3%BB%E7%BB%9F/%E6%BB%A1%E5%AE%A2%E5%AE%9D%E6%99%BA%E6%85%A7%E9%A3%9F%E5%A0%82%E7%B3%BB%E7%BB%9FdownloadWebFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E(XVE-2024-18926).md
- https://rivers.chaitin.cn/blog/cqp3anp0lnec5jjugb30
- https://www.secevery.com/toBugInfo?id=1818483687810048001
- https://cn-sec.com/archives/3036783.html
- https://blog.csdn.net/qq_41904294/article/details/140850725
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
- http://download.csdn.net/blog/column/10118303/140851274
- https://www.ddpoc.com/DVB-2023-5463.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://nosec.org/m/share/5887.html
---

# 满客宝智慧食堂系统 downloadWebFile.swagger 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X0A9nzFk1XUzS96kQ1w8JlVHksvcHI9c_TJlSQPnBF4ZGJJKV1JyfErjoylA-CeXtsGKlaPqvk002mdXqR95ogIBHR7aC-wDPFcGYanKKleC7R0XsjJKBV1G0ehYH6EGKIkIeHOLhw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dir-traversal
- **影响产品**：满客宝智慧食堂系统
- **收录日期**：2024-08-02
- **PoC 状态**：Not yet public

## 描述

满客宝智慧食堂系统存在任意文件读取漏洞。此漏洞是由于downloadWebFile.swagger对用户的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%BB%A1%E5%AE%A2%E5%AE%9D%E6%99%BA%E6%85%A7%E9%A3%9F%E5%A0%82%E7%B3%BB%E7%BB%9F/%E6%BB%A1%E5%AE%A2%E5%AE%9D%E6%99%BA%E6%85%A7%E9%A3%9F%E5%A0%82%E7%B3%BB%E7%BB%9FdownloadWebFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E(XVE-2024-18926).md
- https://rivers.chaitin.cn/blog/cqp3anp0lnec5jjugb30
- https://www.secevery.com/toBugInfo?id=1818483687810048001
- https://cn-sec.com/archives/3036783.html
- https://blog.csdn.net/qq_41904294/article/details/140850725
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
- http://download.csdn.net/blog/column/10118303/140851274
- https://www.ddpoc.com/DVB-2023-5463.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://nosec.org/m/share/5887.html

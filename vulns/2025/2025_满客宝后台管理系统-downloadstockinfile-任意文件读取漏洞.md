---
title: 满客宝后台管理系统 downLoadStockInFile 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 满客宝后台管理系统
published: '2025-06-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/THs4VFzIIYzSUsfj_Hq4GY80PHa_NYd2OZC_GuI9LqdvbIGCzM0Yt-CqnliAq60v1F8odsZT2_j9nEYgWlay-4jul8HsXzsjHbsyBAds93YX-Q5E49PINfLuMA6kAD3gv7_J
references:
- https://cn-sec.com/archives/4422848.html
- https://cn-sec.com/archives/4110738.html
- http://www.wwlib.cn/index.php/artread/artid/21960.html
- https://rivers.chaitin.cn/blog/cqp3anp0lnec5jjugb30
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%BB%A1%E5%AE%A2%E5%AE%9D%E6%99%BA%E6%85%A7%E9%A3%9F%E5%A0%82%E7%B3%BB%E7%BB%9F/%E6%BB%A1%E5%AE%A2%E5%AE%9D%E6%99%BA%E6%85%A7%E9%A3%9F%E5%A0%82%E7%B3%BB%E7%BB%9FdownloadWebFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E(XVE-2024-18926).md
- https://www.secevery.com/toBugInfo?id=1818483687810048001
- https://www.tutusec.com/1920.html
- https://cn-sec.com/archives/tag/%E6%BB%A1%E5%AE%A2%E5%AE%9D%E5%90%8E%E5%8F%B0%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F
---

# 满客宝后台管理系统 downLoadStockInFile 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/THs4VFzIIYzSUsfj_Hq4GY80PHa_NYd2OZC_GuI9LqdvbIGCzM0Yt-CqnliAq60v1F8odsZT2_j9nEYgWlay-4jul8HsXzsjHbsyBAds93YX-Q5E49PINfLuMA6kAD3gv7_J) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：满客宝后台管理系统
- **收录日期**：2025-06-04
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4422848.html
- https://cn-sec.com/archives/4110738.html
- http://www.wwlib.cn/index.php/artread/artid/21960.html
- https://rivers.chaitin.cn/blog/cqp3anp0lnec5jjugb30
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%BB%A1%E5%AE%A2%E5%AE%9D%E6%99%BA%E6%85%A7%E9%A3%9F%E5%A0%82%E7%B3%BB%E7%BB%9F/%E6%BB%A1%E5%AE%A2%E5%AE%9D%E6%99%BA%E6%85%A7%E9%A3%9F%E5%A0%82%E7%B3%BB%E7%BB%9FdownloadWebFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E(XVE-2024-18926).md
- https://www.secevery.com/toBugInfo?id=1818483687810048001
- https://www.tutusec.com/1920.html
- https://cn-sec.com/archives/tag/%E6%BB%A1%E5%AE%A2%E5%AE%9D%E5%90%8E%E5%8F%B0%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F

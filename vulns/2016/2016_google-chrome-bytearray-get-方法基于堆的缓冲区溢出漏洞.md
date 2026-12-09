---
title: Google Chrome ‘ByteArray::Get’方法基于堆的缓冲区溢出漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Google Chrome
published: '2016-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Z6fRi5Evs2b78LcJwlh_dv1e-YEfn3_P84Bu5CVoZ9SVTcjhujwpuNxIqYxdjaKbWW_vOprLcKHXKHIWmegao37FV-bEPddE0oenf3ewDbVMptokyOCQaNaps7nckrpiUPn8Fg
references:
- https://stack.chaitin.com/vuldb/detail/518888a7-35af-46bc-8249-45fe933f2d08
---

# Google Chrome ‘ByteArray::Get’方法基于堆的缓冲区溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z6fRi5Evs2b78LcJwlh_dv1e-YEfn3_P84Bu5CVoZ9SVTcjhujwpuNxIqYxdjaKbWW_vOprLcKHXKHIWmegao37FV-bEPddE0oenf3ewDbVMptokyOCQaNaps7nckrpiUPn8Fg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Google Chrome
- **收录日期**：2016-07-24
- **PoC 状态**：Not yet public

## 描述

Google Chrome是美国谷歌（Google）公司开发的一款Web浏览器。Google sfntly是其中的一个用于使用、编辑和创建基于SFNT字体的字体工具包。 Google Chrome 52.0.2743.82之前版本使用的Google sfntly 2016-06-10之前的版本中的data/byte_array.cc文件中的‘ByteArray::Get’方法存在基于堆的缓冲区溢出漏洞。远程攻击者可借助特制的SFNT字体利用该漏洞造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/518888a7-35af-46bc-8249-45fe933f2d08

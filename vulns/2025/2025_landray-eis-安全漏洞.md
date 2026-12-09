---
title: Landray EIS 安全漏洞
cve: ''
severity: 中危
type: 其他
vendor: landray
product: 蓝凌EIS智慧协同平台
published: '2025-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uNHHk4mrKhGGgMH1XCwIPVfWjiZS86WI2W9FJUvJiTTugfyCqE-I1QFjjyUMILhUwg
references:
- https://stack.chaitin.com/vuldb/detail/701c50f3-4f0b-4812-b528-646daa546227
- https://www.cnblogs.com/0neOr2eR0/p/18723789
- https://mrxn.net/jswz/landray-eis-fl_define_edit-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E5%A4%9A%E4%B8%AA%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-61957
- https://blog.csdn.net/qq_36618918/article/details/135507610
- https://cn-sec.com/archives/2808191.html
- https://xsx.tw/exploit/3430/
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0UniformEntry.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19181).md
- https://www.cnblogs.com/pursue-security/p/17764640.html
- https://cn-sec.com/archives/2359329.html
- https://cn-sec.com/archives/2541145.html
- https://blog.csdn.net/WuYSec/article/details/139592616
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E8%93%9D%E5%87%8CEIS-%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0-api.aspx-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2544293.html
- https://github.com/advisories/GHSA-33c4-c7ch-qm8j
- https://avd.aliyun.com/detail?id=AVD-2025-22214
---

# Landray EIS 安全漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uNHHk4mrKhGGgMH1XCwIPVfWjiZS86WI2W9FJUvJiTTugfyCqE-I1QFjjyUMILhUwg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：蓝凌EIS智慧协同平台
- **收录日期**：2025-01-09
- **PoC 状态**：Not yet public

## 描述

Landray EIS是中国蓝凌（Landray）公司的一个全面的智能协作平台。 Landray EIS 2001版本至2006版本存在安全漏洞，该漏洞源于容易受到SQL注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/701c50f3-4f0b-4812-b528-646daa546227
- https://www.cnblogs.com/0neOr2eR0/p/18723789
- https://mrxn.net/jswz/landray-eis-fl_define_edit-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E5%A4%9A%E4%B8%AA%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-61957
- https://blog.csdn.net/qq_36618918/article/details/135507610
- https://cn-sec.com/archives/2808191.html
- https://xsx.tw/exploit/3430/
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0UniformEntry.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19181).md
- https://www.cnblogs.com/pursue-security/p/17764640.html
- https://cn-sec.com/archives/2359329.html
- https://cn-sec.com/archives/2541145.html
- https://blog.csdn.net/WuYSec/article/details/139592616
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E8%93%9D%E5%87%8CEIS-%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0-api.aspx-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2544293.html
- https://github.com/advisories/GHSA-33c4-c7ch-qm8j
- https://avd.aliyun.com/detail?id=AVD-2025-22214

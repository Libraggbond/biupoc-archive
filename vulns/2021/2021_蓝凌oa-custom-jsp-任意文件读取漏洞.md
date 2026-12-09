---
title: 蓝凌OA custom.jsp 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: landray
product: 蓝凌EKP
published: '2021-05-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2vjlxJjyMVC6Bqjtz5Ac6DBtPmmepXjhOSkfL8xamZWllt9xRuv5kyEm5Xe2atnKMQtMAqm6L9YKtqJ7emK57wrFkmwmZoM
references:
- https://github.com/tzwlhack/Vulnerability/blob/main/%E8%93%9D%E5%87%8COA%20custom.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E8%93%9D%E5%87%8COA-custom.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://developer.volcengine.com/articles/7381543614968496138
- https://zhuanlan.zhihu.com/p/637421624
- https://www.cnblogs.com/pandana/p/14779233.html
- https://github.com/Henry4E36/Landray-read
- https://askding.github.io/Kali/Exploit/Landray-OA.html
- https://zeroday.hitcon.org/vulnerability/ZD-2022-00469
- https://cn-sec.com/archives/364344.html
- https://www.cnblogs.com/cn-gov/p/14961849.html
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.md
- https://nvd.nist.gov/vuln/detail/CVE-2022-34924
---

# 蓝凌OA custom.jsp 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2vjlxJjyMVC6Bqjtz5Ac6DBtPmmepXjhOSkfL8xamZWllt9xRuv5kyEm5Xe2atnKMQtMAqm6L9YKtqJ7emK57wrFkmwmZoM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：蓝凌EKP
- **收录日期**：2021-05-19
- **PoC 状态**：Not yet public

## 描述

Lanling OA是中国Lanling公司的一个 OA 管理系统。 Lanling OA Landray Office Automation (OA)存在安全漏洞。攻击者利用该漏洞通过组件/sys/ui/extend/varkind/custom.jsp 读取任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/tzwlhack/Vulnerability/blob/main/%E8%93%9D%E5%87%8COA%20custom.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E8%93%9D%E5%87%8COA-custom.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://developer.volcengine.com/articles/7381543614968496138
- https://zhuanlan.zhihu.com/p/637421624
- https://www.cnblogs.com/pandana/p/14779233.html
- https://github.com/Henry4E36/Landray-read
- https://askding.github.io/Kali/Exploit/Landray-OA.html
- https://zeroday.hitcon.org/vulnerability/ZD-2022-00469
- https://cn-sec.com/archives/364344.html
- https://www.cnblogs.com/cn-gov/p/14961849.html
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.md
- https://nvd.nist.gov/vuln/detail/CVE-2022-34924

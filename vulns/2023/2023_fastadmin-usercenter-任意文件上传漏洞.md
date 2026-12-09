---
title: FastAdmin usercenter 任意文件上传漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: fastadmin
product: FastAdmin
published: '2023-09-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EMxWnxlAOlubyTYLtNTo9fMD3dlY9lE7S1sxH9h5faCJAEERyHWVHNWeLCoJ_jbk8q4qIC8KLoiyq4og5eUN6xlYmJ-5kIZh
references:
- https://github.com/tzwlhack/Vulnerability/blob/main/FastAdmin%20%E6%A1%86%E6%9E%B6%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://nosec.org/m/share/4713.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/framework/FastAdmin-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cnpanda.net/codeaudit/777.html
- http://www.xcxan.cn/archives/288
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-90404
- https://disk.scan.cm/All_wiki/yougar0.github.io%28%E5%9F%BA%E4%BA%8E%E9%9B%B6%E7%BB%84%E5%85%AC%E5%BC%80%E6%BC%8F%E6%B4%9E%E5%BA%93%20%2B%20PeiQi%E6%96%87%E5%BA%93%E7%9A%84%E4%B8%80%E4%BA%9B%E6%BC%8F%E6%B4%9E%29-20210715/Web%E5%AE%89%E5%85%A8/FastAdmin/FastAdmin%20%E5%89%8D%E5%8F%B0%E5%88%86%E7%89%87%E4%BC%A0%E8%BE%93%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://brands.cnblogs.com/tencentcloud/p/9895
- https://zhuanlan.zhihu.com/p/370194820
- https://exp1orer.github.io/2021/04/02/FastAdmin%E5%89%8D%E5%8F%B0%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/
- https://github.com/advisories/GHSA-rc7g-prg9-344f
- https://github.com/2696607060/FastAdmin_Upload-RCE
---

# FastAdmin usercenter 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EMxWnxlAOlubyTYLtNTo9fMD3dlY9lE7S1sxH9h5faCJAEERyHWVHNWeLCoJ_jbk8q4qIC8KLoiyq4og5eUN6xlYmJ-5kIZh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：FastAdmin
- **收录日期**：2023-09-11
- **PoC 状态**：Not yet public

## 描述

FastAdmin是一款基于ThinkPHP和Bootstrap的后台开发框架、开放会员中心的站点，上传特定文件可直接GetShell。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/tzwlhack/Vulnerability/blob/main/FastAdmin%20%E6%A1%86%E6%9E%B6%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://nosec.org/m/share/4713.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/framework/FastAdmin-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cnpanda.net/codeaudit/777.html
- http://www.xcxan.cn/archives/288
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-90404
- https://disk.scan.cm/All_wiki/yougar0.github.io%28%E5%9F%BA%E4%BA%8E%E9%9B%B6%E7%BB%84%E5%85%AC%E5%BC%80%E6%BC%8F%E6%B4%9E%E5%BA%93%20%2B%20PeiQi%E6%96%87%E5%BA%93%E7%9A%84%E4%B8%80%E4%BA%9B%E6%BC%8F%E6%B4%9E%29-20210715/Web%E5%AE%89%E5%85%A8/FastAdmin/FastAdmin%20%E5%89%8D%E5%8F%B0%E5%88%86%E7%89%87%E4%BC%A0%E8%BE%93%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://brands.cnblogs.com/tencentcloud/p/9895
- https://zhuanlan.zhihu.com/p/370194820
- https://exp1orer.github.io/2021/04/02/FastAdmin%E5%89%8D%E5%8F%B0%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/
- https://github.com/advisories/GHSA-rc7g-prg9-344f
- https://github.com/2696607060/FastAdmin_Upload-RCE

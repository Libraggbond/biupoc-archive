---
title: 金和OA C6 OpenFile.aspx 后台越权敏感文件遍历漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 金和
product: 金和OA
published: '2025-07-21 16:38:11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Oqeb7enT3p4Kr8OD2EGi0E14XdISiu5mVJnY072rDyNhRH6-8bSKxJXx1Xn-OWk0hS_U8Hq10IGb1lulNKf7NUggxTHctqNd5aUZdipFmBSv6cX2rAplcrc
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%87%91%E5%92%8COA-C6-OpenFile.aspx-%E5%90%8E%E5%8F%B0%E8%B6%8A%E6%9D%83%E6%95%8F%E6%84%9F%E6%96%87%E4%BB%B6%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://www.saury.net/1478.html
- https://github.com/Threekiii/Awesome-POC
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/_book/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA%20C6%20%E5%90%8E%E5%8F%B0%E8%B6%8A%E6%9D%83%E6%95%8F%E6%84%9F%E6%96%87%E4%BB%B6%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.html
- https://github.com/SexyBeast233/SecBooks/blob/main/%E3%80%90%E6%96%87%E5%BA%93%E3%80%91peiqi%E6%96%87%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E9%87%91%E5%92%8COA/README.md
- https://www.saury.net/poc-navigation
---

# 金和OA C6 OpenFile.aspx 后台越权敏感文件遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Oqeb7enT3p4Kr8OD2EGi0E14XdISiu5mVJnY072rDyNhRH6-8bSKxJXx1Xn-OWk0hS_U8Hq10IGb1lulNKf7NUggxTHctqNd5aUZdipFmBSv6cX2rAplcrc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：金和OA
- **收录日期**：2025-07-21 16:38:11
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%87%91%E5%92%8COA-C6-OpenFile.aspx-%E5%90%8E%E5%8F%B0%E8%B6%8A%E6%9D%83%E6%95%8F%E6%84%9F%E6%96%87%E4%BB%B6%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://www.saury.net/1478.html
- https://github.com/Threekiii/Awesome-POC
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/_book/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA%20C6%20%E5%90%8E%E5%8F%B0%E8%B6%8A%E6%9D%83%E6%95%8F%E6%84%9F%E6%96%87%E4%BB%B6%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.html
- https://github.com/SexyBeast233/SecBooks/blob/main/%E3%80%90%E6%96%87%E5%BA%93%E3%80%91peiqi%E6%96%87%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E9%87%91%E5%92%8COA/README.md
- https://www.saury.net/poc-navigation

---
title: Interlib图书馆集群管理系统 /interlib/downLoad 任意文件下载漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: Interlib
published: '2025-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7J-ax2XuZnfytdRMWztSCaGSy6zVafjHgY91XHa2c6JO4q0IvgCOENKJ2dAMfN62_wDj9V_qPWcwDg22M9_nZYHXupNZixJtE2KVX1tPflIgvqNyD-j1lgEleHHNt0J-XL6fbwxgCw
references:
- https://www.secevery.com/toBugInfo?id=1900081988327227394
- https://github.com/Henry4E36/Interlib-read
- https://www.ddpoc.com/DVB-2023-5328.html
- https://peiqi.wgpsec.org/wiki/webapp/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6%20%E5%9B%BE%E4%B9%A6%E9%A6%86%E7%AB%99%E7%BE%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://www.ddpoc.com/DVB-2021-2514.html
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6%20%E5%9B%BE%E4%B9%A6%E9%A6%86%E7%AB%99%E7%BE%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
---

# Interlib图书馆集群管理系统 /interlib/downLoad 任意文件下载漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7J-ax2XuZnfytdRMWztSCaGSy6zVafjHgY91XHa2c6JO4q0IvgCOENKJ2dAMfN62_wDj9V_qPWcwDg22M9_nZYHXupNZixJtE2KVX1tPflIgvqNyD-j1lgEleHHNt0J-XL6fbwxgCw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：Interlib
- **收录日期**：2025-03-13
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1900081988327227394
- https://github.com/Henry4E36/Interlib-read
- https://www.ddpoc.com/DVB-2023-5328.html
- https://peiqi.wgpsec.org/wiki/webapp/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6%20%E5%9B%BE%E4%B9%A6%E9%A6%86%E7%AB%99%E7%BE%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://www.ddpoc.com/DVB-2021-2514.html
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6%20%E5%9B%BE%E4%B9%A6%E9%A6%86%E7%AB%99%E7%BE%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md

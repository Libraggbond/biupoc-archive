---
title: 海康威视运行管理中心 downloadCsv 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 海康威视
product: 海康威视运行管理中心
published: '2025-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/77XqYHvhr6QJU8DDPaR-9sYDJNfIqK_27-QHxQvEKss9Gvf2xL_kEGGRzyYiVTAO4OA9CojxQo0AHBpt7pOr77i1JhWpz6MkDlLBnoi6awar4mSE24nXcjalifdiXw
references:
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2download%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2829834.html
- https://blog.csdn.net/m0_71285176/article/details/135505311
- https://github.com/zan8in/wy876-POC/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2download%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.lmboke.com/archives/hai-kang-wei-shi-zong-he-an-fang-guan-li-ping-tai-ren-yi-wen-jian-du-qu-lou-dong
- https://cn-sec.com/archives/2818273.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/HIKVISION-iVMS-8700%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-download-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2401_83799022/article/details/142331219
---

# 海康威视运行管理中心 downloadCsv 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/77XqYHvhr6QJU8DDPaR-9sYDJNfIqK_27-QHxQvEKss9Gvf2xL_kEGGRzyYiVTAO4OA9CojxQo0AHBpt7pOr77i1JhWpz6MkDlLBnoi6awar4mSE24nXcjalifdiXw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：海康威视运行管理中心
- **收录日期**：2025-02-06
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/0day404/HV-2024-POC/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2download%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2829834.html
- https://blog.csdn.net/m0_71285176/article/details/135505311
- https://github.com/zan8in/wy876-POC/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2download%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.lmboke.com/archives/hai-kang-wei-shi-zong-he-an-fang-guan-li-ping-tai-ren-yi-wen-jian-du-qu-lou-dong
- https://cn-sec.com/archives/2818273.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/HIKVISION-iVMS-8700%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-download-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2401_83799022/article/details/142331219

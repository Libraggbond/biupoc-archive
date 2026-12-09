---
title: 三汇SMG系统debug.php命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 三汇SMG系统
published: '2023-10-07 10:22:25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OhZENkcpHUGwyip8SS2tZuSkgUildBX7h4Tb2sygb0i_Ab6iEYnSJ_Vjdybcz953lPzMnkTHFGzYKH2BiS3Ic-nCreF8
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E4%B8%89%E6%B1%87%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6/%E4%B8%89%E6%B1%87%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6debug.php%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_45790890/article/details/141329684
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%B8%89%E6%B1%87SMG-%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6-down.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/synway-down-fileread.html
- https://peiqi.wgpsec.org/wiki/webapp/%E4%B8%89%E6%B1%87/%E4%B8%89%E6%B1%87SMG%20%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6%20down.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://www.saury.net/poc-navigation
- https://github.com/Threekiii/Awesome-POC
---

# 三汇SMG系统debug.php命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OhZENkcpHUGwyip8SS2tZuSkgUildBX7h4Tb2sygb0i_Ab6iEYnSJ_Vjdybcz953lPzMnkTHFGzYKH2BiS3Ic-nCreF8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：三汇SMG系统
- **收录日期**：2023-10-07 10:22:25
- **PoC 状态**：Not yet public

## 描述

三汇SMG系统debug.php存在命令执行漏洞，可导致系统被非法控制

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E4%B8%89%E6%B1%87%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6/%E4%B8%89%E6%B1%87%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6debug.php%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_45790890/article/details/141329684
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%B8%89%E6%B1%87SMG-%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6-down.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/synway-down-fileread.html
- https://peiqi.wgpsec.org/wiki/webapp/%E4%B8%89%E6%B1%87/%E4%B8%89%E6%B1%87SMG%20%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6%20down.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://www.saury.net/poc-navigation
- https://github.com/Threekiii/Awesome-POC

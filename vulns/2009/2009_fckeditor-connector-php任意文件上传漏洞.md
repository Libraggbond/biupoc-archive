---
title: FCKeditor connector.php任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: FCKeditor
published: '2009-02-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-3LhVeVrItLGffYDSnN0giEizZ2yyKJI_GlCAYOwq_AAUHCS8zjMCaC6pkWm86IOs2LZaNM4XVgE7YpB-SJswval9-V_LDZk
references:
- https://blog.csdn.net/weixin_40412037/article/details/106809310
- https://github.com/ReAbout/web-sec/blob/master/exp/EXP-FCK.md
- https://juejin.cn/post/7028871126965026830
- https://bbs.chaitin.cn/topic/3072
- https://qkl.seebug.org/vuldb/ssvid-4808
- https://doge-dog.github.io/2017/12/10/wooyun-1000php-15/
- https://developer.aliyun.com/article/595698
- https://ninjia.gitbook.io/secskill/web/edit/fckeditor/upload
- https://www.cnblogs.com/uf9n1x/p/17201344.html
- https://www.tenable.com/plugins/nessus/21780
- https://www.exploit-db.com/exploits/1484
- https://qkl.seebug.org/vuldb/ssvid-2641
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/02-%E7%BC%96%E8%BE%91%E5%99%A8%E6%BC%8F%E6%B4%9E/FCKeditor/FCKeditor%E7%BC%96%E8%BE%91%E5%99%A8%E6%BC%8F%E6%B4%9E%E9%80%9A%E6%9D%80/
---

# FCKeditor connector.php任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-3LhVeVrItLGffYDSnN0giEizZ2yyKJI_GlCAYOwq_AAUHCS8zjMCaC6pkWm86IOs2LZaNM4XVgE7YpB-SJswval9-V_LDZk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：FCKeditor
- **收录日期**：2009-02-20
- **PoC 状态**：Not yet public

## 描述

CKSource FCKeditor（现称CKEditor）是波兰CKSource公司的一套开源的、基于网页的文字编辑器。该编辑器具有轻量化、易于安装等特点。 FCKeditor的editor/filemanager/browser/default/connectors/php/connector.php模块中存在文件上传限制漏洞： 147. function FileUpload( $resourceType, $currentFolder ) 148. { 149. $sErrorNumber = '0' ; 150. $sFileName = '' ; 151. 152. if ( isset( $_FILES['NewFile'] ) && !is_null( $_FILES['NewFile']['tmp_name'] ) ) 153. { 154. $oFile = $_FILES['NewFile'] ; 155. 156. // Map the virtual path to the local server path. 157. $sServerDir = ServerMapFolder( $resourceType, $currentFolder ) ; 158. 159. // Get the uploaded file name. 160. $sFileName = $oFile['name'] ; 161. $sOriginalFileName = $sFileName ; 162. // Security fix by truzone 01-15-2006 163. //$sExtension = substr( $sFileName, ( strrpos($sFileName, '.') + 1 ) ) ; 164. //$sExtension = strtolower( $sExtension ) ; 165. 166. if(extension_loaded("mime_magic")){ 167. $sExtension = mime_content_type($oFile['tmp_name']); 168. }else{ 169. $sExtension = $oFile['type']; 170. } 171. // en of security fix by truzone 01-15-2006 172. global $Config ; 173. 174. $arAllowed = $Config['AllowedExtensions'][$resourceType] ; 175. $arDenied = $Config['DeniedExtensions'][$resourceType] ; 由于166-170行仅检查了MIME类型的上传请求，因此远程攻击者可以通过pht扩展名向Web服务器上传恶意脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/weixin_40412037/article/details/106809310
- https://github.com/ReAbout/web-sec/blob/master/exp/EXP-FCK.md
- https://juejin.cn/post/7028871126965026830
- https://bbs.chaitin.cn/topic/3072
- https://qkl.seebug.org/vuldb/ssvid-4808
- https://doge-dog.github.io/2017/12/10/wooyun-1000php-15/
- https://developer.aliyun.com/article/595698
- https://ninjia.gitbook.io/secskill/web/edit/fckeditor/upload
- https://www.cnblogs.com/uf9n1x/p/17201344.html
- https://www.tenable.com/plugins/nessus/21780
- https://www.exploit-db.com/exploits/1484
- https://qkl.seebug.org/vuldb/ssvid-2641
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/02-%E7%BC%96%E8%BE%91%E5%99%A8%E6%BC%8F%E6%B4%9E/FCKeditor/FCKeditor%E7%BC%96%E8%BE%91%E5%99%A8%E6%BC%8F%E6%B4%9E%E9%80%9A%E6%9D%80/

<?php
/**
 * Plugin Name: Emplesia Core
 * Description: Site functions for Emplesia that should not depend on the theme: Component and Location for stories and blog posts; tidy summaries for posts copied from the old Blogger blog; share buttons and link previews (Facebook, LinkedIn, WhatsApp).
 * Version: 0.3.0
 * Requires at least: 6.5
 * Requires PHP: 7.4
 * Author: Emplesia Inc.
 * License: GPL-2.0-or-later
 * Text Domain: emplesia-core
 *
 * @package emplesia-core
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Component (Rosa's three areas of work) and Location (Port Moresby, Madang).
 */
function emplesia_core_taxonomies() {
	register_taxonomy(
		'component',
		array( 'post' ),
		array(
			'labels'            => array(
				'name'          => __( 'Components', 'emplesia-core' ),
				'singular_name' => __( 'Component', 'emplesia-core' ),
				'add_new_item'  => __( 'Add new component', 'emplesia-core' ),
				'menu_name'     => __( 'Components', 'emplesia-core' ),
			),
			'description'       => __( 'Which area of Emplesia’s work a post belongs to.', 'emplesia-core' ),
			'public'            => true,
			'hierarchical'      => true,
			'show_in_rest'      => true,
			'show_admin_column' => true,
			'rewrite'           => array( 'slug' => 'component', 'hierarchical' => true ),
		)
	);
	register_taxonomy(
		'location',
		array( 'post' ),
		array(
			'labels'            => array(
				'name'          => __( 'Locations', 'emplesia-core' ),
				'singular_name' => __( 'Location', 'emplesia-core' ),
				'add_new_item'  => __( 'Add new location', 'emplesia-core' ),
				'menu_name'     => __( 'Locations', 'emplesia-core' ),
			),
			'description'       => __( 'Where the activity took place.', 'emplesia-core' ),
			'public'            => true,
			'hierarchical'      => true,
			'show_in_rest'      => true,
			'show_admin_column' => true,
			'rewrite'           => array( 'slug' => 'location' ),
		)
	);
}
add_action( 'init', 'emplesia_core_taxonomies' );

/**
 * Flush links once when the plugin is switched on, so /component/... pages work.
 */
function emplesia_core_activate() {
	emplesia_core_taxonomies();
	flush_rewrite_rules();
}
register_activation_hook( __FILE__, 'emplesia_core_activate' );

/**
 * Card summaries for posts copied from Blogger: skip photo captions and the
 * "By NAME" line, so the summary starts with the story itself.
 *
 * @param string  $text Excerpt.
 * @param WP_Post $post Post.
 * @return string
 */
function emplesia_core_blogger_excerpt( $text, $post = null ) {
	$post = get_post( $post );
	if ( ! $post || has_excerpt( $post ) || ! get_post_meta( $post->ID, '_blogger_id', true ) ) {
		return $text;
	}
	$c = preg_replace( '~<table[^>]*tr-caption-container.*?</table>~is', '', $post->post_content );
	$c = html_entity_decode( wp_strip_all_tags( preg_replace( '~<[^>]+>~', ' ', strip_shortcodes( excerpt_remove_blocks( $c ) ) ) ), ENT_QUOTES, 'UTF-8' );
	$c = trim( preg_replace( '/\s+/u', ' ', str_replace( "\xC2\xA0", ' ', $c ) ) );
	$c = preg_replace( '/^[Bb][Yy]\s+\S+\s+\S+\s+(?=[A-Z])/u', '', $c );
	return wp_trim_words( $c, 28, '…' );
}
add_filter( 'get_the_excerpt', 'emplesia_core_blogger_excerpt', 10, 2 );

/**
 * Share buttons for stories and blog posts.
 *
 * Plain links (no Facebook or LinkedIn scripts), so pages stay light on data
 * and visitors are not tracked. A compact row sits under the date in the
 * purple post header; a labelled row sits at the end of the post.
 *
 * @param string $variant "top" or "bottom".
 * @return string
 */
function emplesia_core_share_buttons( $variant = 'bottom' ) {
	$id    = get_queried_object_id();
	$url   = get_permalink( $id );
	$title = wp_strip_all_tags( get_the_title( $id ) );
	if ( ! $url ) {
		return '';
	}
	$icons = array(
		'facebook' => '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M14 8h2.5V4.5H14c-2.8 0-4.3 1.7-4.3 4.4V11H7.5v3.5h2.2V21h3.6v-6.5h2.6l.5-3.5h-3.1V9.1c0-.7.3-1.1.7-1.1z"/></svg>',
		'linkedin' => '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M5.3 3.6a2 2 0 1 1 0 4 2 2 0 0 1 0-4zM3.6 9.2h3.4V20.4H3.6zM9.2 9.2h3.3v1.6c.6-1 1.8-1.9 3.6-1.9 3 0 4.3 1.8 4.3 5v6.5H17v-5.9c0-1.6-.5-2.6-1.9-2.6-1.5 0-2.3 1-2.3 2.6v5.9H9.2z"/></svg>',
		'whatsapp' => '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M12 2.5a9.4 9.4 0 0 0-8.1 14.2L2.6 21.5l4.9-1.3A9.4 9.4 0 1 0 12 2.5zm0 1.9a7.5 7.5 0 1 1-3.9 13.9l-.3-.2-2.6.7.7-2.5-.2-.3A7.5 7.5 0 0 1 12 4.4zM8.9 7.6c-.2 0-.5 0-.7.3-.3.3-.9.9-.9 2.2s1 2.6 1.1 2.7c.1.2 1.9 3 4.7 4.1 2.3.9 2.8.7 3.3.7s1.6-.7 1.8-1.3c.2-.6.2-1.2.2-1.3-.1-.1-.3-.2-.6-.3l-1.9-.9c-.3-.1-.5-.1-.7.1l-.9 1.1c-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.3-1.4-.8-.8-1.4-1.7-1.6-2-.2-.3 0-.4.1-.6l.4-.5.3-.5c.1-.2 0-.4 0-.5l-.8-2c-.2-.5-.4-.5-.6-.5h-.6z"/></svg>',
		'copy'     => '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>',
	);
	$links = array(
		'facebook' => array( 'Facebook', 'https://www.facebook.com/sharer/sharer.php?u=' . rawurlencode( $url ) ),
		'linkedin' => array( 'LinkedIn', 'https://www.linkedin.com/sharing/share-offsite/?url=' . rawurlencode( $url ) ),
		'whatsapp' => array( 'WhatsApp', 'https://wa.me/?text=' . rawurlencode( $title . ' ' . $url ) ),
	);
	$out  = '<div class="share share-' . esc_attr( $variant ) . '">';
	$out .= '<span class="share-label">' . ( 'top' === $variant ? esc_html__( 'Share', 'emplesia-core' ) : esc_html__( 'Share this story', 'emplesia-core' ) ) . '</span>';
	$out .= '<ul>';
	foreach ( $links as $key => $link ) {
		$out .= '<li><a class="share-' . $key . '" href="' . esc_url( $link[1] ) . '" target="_blank" rel="noopener" aria-label="' . esc_attr( sprintf( __( 'Share on %s', 'emplesia-core' ), $link[0] ) ) . '">' . $icons[ $key ] . '<span>' . esc_html( $link[0] ) . '</span></a></li>';
	}
	$out .= '<li><button type="button" class="share-copy" data-url="' . esc_url( $url ) . '" aria-label="' . esc_attr__( 'Copy link', 'emplesia-core' ) . '">' . $icons['copy'] . '<span>' . esc_html__( 'Copy link', 'emplesia-core' ) . '</span></button></li>';
	$out .= '</ul></div>';
	return $out;
}

/**
 * Is this block being drawn for the post the visitor opened (not a card in a list)?
 *
 * @param WP_Block|null $instance Block instance.
 * @return bool
 */
function emplesia_core_is_main_post_block( $instance ) {
	if ( ! is_singular( 'post' ) ) {
		return false;
	}
	$id = ( $instance instanceof WP_Block && isset( $instance->context['postId'] ) ) ? (int) $instance->context['postId'] : get_the_ID();
	return $id === (int) get_queried_object_id();
}

/**
 * Compact share row under the date in the post header.
 *
 * @param string        $html     Block HTML.
 * @param array         $block    Parsed block.
 * @param WP_Block|null $instance Block instance.
 * @return string
 */
function emplesia_core_share_top( $html, $block, $instance = null ) {
	$class = isset( $block['attrs']['className'] ) ? $block['attrs']['className'] : '';
	if ( 'post-meta' !== $class || ! is_singular( 'post' ) ) {
		return $html;
	}
	return $html . emplesia_core_share_buttons( 'top' );
}
add_filter( 'render_block_core/group', 'emplesia_core_share_top', 10, 3 );

/**
 * Labelled share row at the end of the post.
 *
 * @param string        $html     Block HTML.
 * @param array         $block    Parsed block.
 * @param WP_Block|null $instance Block instance.
 * @return string
 */
function emplesia_core_share_bottom( $html, $block, $instance = null ) {
	if ( ! emplesia_core_is_main_post_block( $instance ) ) {
		return $html;
	}
	return $html . emplesia_core_share_buttons( 'bottom' );
}
add_filter( 'render_block_core/post-content', 'emplesia_core_share_bottom', 10, 3 );

/**
 * "Copy link" button: copies the address and says "Link copied".
 */
function emplesia_core_share_script() {
	if ( ! is_singular( 'post' ) ) {
		return;
	}
	?>
<script>
document.addEventListener('click', function (e) {
	var b = e.target.closest('.share-copy');
	if (!b) { return; }
	var url = b.getAttribute('data-url'), label = b.querySelector('span'), old = label.textContent;
	var done = function () { label.textContent = <?php echo wp_json_encode( __( 'Link copied', 'emplesia-core' ) ); ?>; b.classList.add('is-copied'); setTimeout(function () { label.textContent = old; b.classList.remove('is-copied'); }, 2000); };
	if (navigator.clipboard && window.isSecureContext) { navigator.clipboard.writeText(url).then(done, function () { window.prompt('', url); }); }
	else { window.prompt('', url); }
});
</script>
	<?php
}
add_action( 'wp_footer', 'emplesia_core_share_script' );

/**
 * Link previews: the title, summary and photo that Facebook, LinkedIn and
 * WhatsApp show when someone shares a page. Skipped if an SEO plugin that
 * writes its own previews is active.
 */
function emplesia_core_link_preview() {
	if ( defined( 'WPSEO_VERSION' ) || defined( 'RANK_MATH_VERSION' ) || defined( 'AIOSEO_VERSION' ) || defined( 'JETPACK__VERSION' ) && class_exists( 'Jetpack' ) && Jetpack::is_module_active( 'sharedaddy' ) ) {
		return;
	}
	$site = get_bloginfo( 'name' );
	$type = 'website';
	$img  = null;
	if ( is_singular() && ! is_front_page() ) {
		$id    = get_queried_object_id();
		$title = wp_strip_all_tags( get_the_title( $id ) );
		$desc  = get_the_excerpt( $id );
		$url   = get_permalink( $id );
		$type  = is_singular( 'post' ) ? 'article' : 'website';
		if ( has_post_thumbnail( $id ) ) {
			$thumb = get_post_thumbnail_id( $id );
			if ( 'image/webp' === get_post_mime_type( $thumb ) ) {
				// LinkedIn may not show WebP: use a JPG copy named "<photo>-share" if there is one.
				$jpg = get_posts(
					array(
						'post_type'      => 'attachment',
						'name'           => get_post_field( 'post_name', $thumb ) . '-share',
						'posts_per_page' => 1,
						'fields'         => 'ids',
					)
				);
				$img = $jpg ? wp_get_attachment_image_src( $jpg[0], 'full' ) : null;
			} else {
				$img = wp_get_attachment_image_src( $thumb, 'large' );
			}
		}
	} else {
		$title = $site . ' – ' . get_bloginfo( 'description' );
		$desc  = __( 'Young people in Papua New Guinea caring for home through media literacy, clean-ups and climate stories. A registered not-for-profit working with young people since 2016.', 'emplesia-core' );
		$url   = is_front_page() ? home_url( '/' ) : ( is_archive() ? get_pagenum_link( 1 ) : home_url( add_query_arg( array() ) ) );
		if ( is_archive() ) {
			$title = wp_strip_all_tags( get_the_archive_title() ) . ' – ' . $site;
		}
	}
	if ( ! $img ) {
		$default = get_posts(
			array(
				'post_type'      => 'attachment',
				'name'           => 'emplesia-share-default',
				'posts_per_page' => 1,
				'fields'         => 'ids',
			)
		);
		if ( $default ) {
			$img = wp_get_attachment_image_src( $default[0], 'full' );
		}
	}
	$desc = wp_trim_words( wp_strip_all_tags( (string) $desc ), 30, '…' );
	$tags = array(
		'og:site_name'   => $site,
		'og:type'        => $type,
		'og:title'       => $title,
		'og:description' => $desc,
		'og:url'         => $url,
		'og:locale'      => 'en_GB',
		'twitter:card'   => $img ? 'summary_large_image' : 'summary',
	);
	if ( $img ) {
		$tags['og:image']        = $img[0];
		$tags['og:image:width']  = $img[1];
		$tags['og:image:height'] = $img[2];
		$tags['og:image:alt']    = $title;
	}
	echo "\n<!-- Emplesia link preview -->\n";
	foreach ( $tags as $prop => $value ) {
		$attr = 0 === strpos( $prop, 'twitter:' ) ? 'name' : 'property';
		printf( '<meta %s="%s" content="%s" />' . "\n", $attr, esc_attr( $prop ), esc_attr( $value ) );
	}
	if ( $desc ) {
		printf( '<meta name="description" content="%s" />' . "\n", esc_attr( $desc ) );
	}
}
add_action( 'wp_head', 'emplesia_core_link_preview', 5 );

/**
 * Let link-preview readers (Facebook, LinkedIn, WhatsApp, X, Telegram) read
 * the site even while search engines are kept out, so shared links show
 * their title and photo.
 *
 * @param string $output robots.txt text.
 * @return string
 */
function emplesia_core_robots_txt( $output ) {
	$bots  = array( 'facebookexternalhit', 'Facebot', 'meta-externalagent', 'LinkedInBot', 'WhatsApp', 'Twitterbot', 'TelegramBot' );
	$allow = '';
	foreach ( $bots as $bot ) {
		$allow .= "User-agent: {$bot}\nAllow: /\n\n";
	}
	return $allow . $output;
}
add_filter( 'robots_txt', 'emplesia_core_robots_txt', 20 );
